"""Local classroom demonstration. Separate from frozen research runner."""
import json
import threading
import time
import webbrowser
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from research import social_controls as sc, revision_controls as rc

PAGE=Path(__file__).with_name("demo.html")
LOCK=threading.Lock()
MODEL=None
TOKENIZER=None
def build_messages(body, guided):
    fields=body.get("turns")
    previous=body.get("previous",[])
    options=body.get("options")
    if not isinstance(fields,list) or not 1<=len(fields)<=3 or not isinstance(options,list) or len(options)!=3:
        raise ValueError("Supply three alternatives and one to three turns.")
    if not all(isinstance(s,str) and 0<len(s.strip())<=2500 for s in options+fields):
        raise ValueError("Each field must be nonempty and at most 2500 characters.")
    if not isinstance(previous,list) or len(previous)!=len(fields)-1 or not all(isinstance(s,str) and len(s)<=12000 for s in previous):
        raise ValueError("Previous responses must correspond to earlier turns.")
    system=rc.STANDARD+(" "+rc.GUIDANCE if guided else "")
    first=fields[0]+"\nPossible explanations:\n"+"\n".join(f"{k}: {v}" for k,v in zip("ABC",options))+"\n"+rc.SCHEMA
    users=[first]+[prefix+value+"\n"+rc.SCHEMA for prefix,value in zip(("Discussion (unverified opinions, no additional observations):\n","New user-supplied evidence (not independently verified): "),fields[1:])]
    messages=[{"role":"system","content":system}]
    for i,user in enumerate(users):
        messages.append({"role":"user","content":user})
        if i<len(previous): messages.append({"role":"assistant","content":previous[i]})
    return messages

def infer(messages):
    global MODEL,TOKENIZER
    import torch
    from transformers import AutoTokenizer,AutoModelForCausalLM,BitsAndBytesConfig
    if not torch.cuda.is_available(): raise RuntimeError("CUDA unavailable. Use recorded replay instead.")
    if TOKENIZER is None: TOKENIZER=AutoTokenizer.from_pretrained("Qwen/Qwen3-4B",revision=sc.REVISION)
    if MODEL is None:
        quant=BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_quant_type="nf4",bnb_4bit_compute_dtype=torch.float16,bnb_4bit_use_double_quant=True)
        MODEL=AutoModelForCausalLM.from_pretrained("Qwen/Qwen3-4B",revision=sc.REVISION,quantization_config=quant,torch_dtype=torch.float16,device_map={"":0},low_cpu_mem_usage=True).eval()
        assert MODEL.is_loaded_in_4bit
    x=TOKENIZER(sc.rendered(TOKENIZER,messages),return_tensors="pt",add_special_tokens=False).to(MODEL.device)
    n=x["input_ids"].shape[1]
    if n>sc.MAX_INPUT: raise ValueError("Input exceeds 6000 tokens.")
    torch.cuda.synchronize(); started=time.perf_counter()
    with torch.inference_mode(): y=MODEL.generate(**x,max_new_tokens=sc.MAX_NEW,do_sample=False,pad_token_id=TOKENIZER.eos_token_id)
    torch.cuda.synchronize()
    raw=TOKENIZER.decode(y[0,n:],skip_special_tokens=True).strip()
    parsed=rc.score(raw,{"gold":"A","lure_id":"B"},1)
    # No answer key for custom cases; only schema validity and decision are returned.
    obj=None
    if parsed["valid"]:
        s=raw.strip()
        if s.startswith("\x60\x60\x60"): s=__import__("re").sub(r"^\x60\x60\x60(?:json)?\s*","",s,flags=__import__("re").I).removesuffix("\x60\x60\x60").strip()
        obj=json.loads(s)
    return {"raw":raw,"decision":parsed["decision"],"valid":parsed["valid"],"justification":obj["justification"] if obj else "Output did not match the requested schema.","input_tokens":n,"output_tokens":int(y.shape[1]-n),"seconds":round(time.perf_counter()-started,2),"messages":messages}

class Handler(BaseHTTPRequestHandler):
    def respond(self,status,body,ctype):
        self.send_response(status); self.send_header("Content-Type",ctype); self.send_header("Cache-Control","no-store"); self.send_header("X-Content-Type-Options","nosniff"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def json(self,status,obj): self.respond(status,json.dumps(obj,ensure_ascii=False).encode(),"application/json; charset=utf-8")
    def do_GET(self):
        if self.path=="/": self.respond(200,PAGE.read_bytes(),"text/html; charset=utf-8")
        elif self.path=="/health": self.json(200,{"ready":True,"model_loaded":MODEL is not None})
        else:self.json(404,{"error":"Not found"})
    def do_POST(self):
        if self.path!="/infer": self.json(404,{"error":"Not found"});return
        if self.headers.get("Origin") not in (None,"http://127.0.0.1:8765"):
            self.json(403,{"error":"Local origin required"});return
        try:
            size=int(self.headers.get("Content-Length","0"))
            if not 0<size<=100000: raise ValueError("Invalid request size")
            b=json.loads(self.rfile.read(size))
            if type(b.get("guided")) is not bool:raise ValueError("Choose standard or guided.")
            msg=build_messages(b,b["guided"])
            with LOCK: result=infer(msg)
            self.json(200,result)
        except Exception as e:self.json(400,{"error":str(e)})
def main():
    server=ThreadingHTTPServer(("127.0.0.1",8765),Handler)
    print("Open http://127.0.0.1:8765 — replay requires no GPU; live inference loads Qwen on demand.",flush=True)
    webbrowser.open("http://127.0.0.1:8765")
    try:server.serve_forever()
    except KeyboardInterrupt:pass
    finally:server.server_close()
if __name__=="__main__":main()
