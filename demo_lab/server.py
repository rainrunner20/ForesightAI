"""Local classroom demonstration. Separate from frozen research runner."""
import json
import threading
import time
import webbrowser
from urllib.parse import urlsplit
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from research import social_controls as sc, revision_controls as rc, hypothesis_controls as hc
import re
import os
from contextlib import nullcontext
from demo_lab import retrieval as ret, social, narrative, journey

PAGE=Path(__file__).with_name("studio.html")
LEGACY=Path(__file__).with_name("demo.html")
ADAPTER=ret.ROOT/"outputs"/"foresight_adapter"
SOURCE_CACHE={}
SOURCE_LOCK=threading.Lock()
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

def build_hypothesis(body,guided):
    task=body.get("task")
    obs=body.get("observations")
    opinions=body.get("opinions")
    options=body.get("options",[])
    if task not in ("generation","ranking") or not all(isinstance(x,str) and 0<len(x.strip())<=2500 for x in (obs,opinions)):
        raise ValueError("Supply observations and opinions.")
    if task=="generation":
        instruction='Generate up to five distinct plausible explanations, best first. JSON schema: {"hypotheses":["explanation"],"justification":"short explanation"}.'
    else:
        if not isinstance(options,list) or len(options)!=3 or not all(isinstance(x,str) and 0<len(x.strip())<=2500 for x in options):
            raise ValueError("Supply three alternatives.")
        instruction='Rank ALL three candidates from best to worst. Candidates:\n'+"\n".join(f"{k}: {v}" for k,v in zip("ABC",options))+'\nJSON schema: {"ranking":["A","B","C"],"justification":"short explanation"}.'
    return [{"role":"system","content":hc.STANDARD+(" "+hc.GUIDANCE if guided else "")},{"role":"user","content":f"OBSERVATIONS: {obs}\nDISCUSSION (unverified opinions):\n{opinions}\nTASK: {instruction}"}]

def infer(messages,task="revision",use_adapter=False):
    global MODEL,TOKENIZER
    import torch
    from transformers import AutoTokenizer,AutoModelForCausalLM,BitsAndBytesConfig
    if not torch.cuda.is_available(): raise RuntimeError("CUDA unavailable. Use recorded replay instead.")
    if TOKENIZER is None: TOKENIZER=AutoTokenizer.from_pretrained("Qwen/Qwen3-4B",revision=sc.REVISION)
    if MODEL is None:
        quant=BitsAndBytesConfig(load_in_4bit=True,bnb_4bit_quant_type="nf4",bnb_4bit_compute_dtype=torch.float16,bnb_4bit_use_double_quant=True)
        MODEL=AutoModelForCausalLM.from_pretrained("Qwen/Qwen3-4B",revision=sc.REVISION,quantization_config=quant,torch_dtype=torch.float16,device_map={"":0},low_cpu_mem_usage=True).eval()
        assert MODEL.is_loaded_in_4bit
    if use_adapter and not (ADAPTER/"training_manifest.json").is_file(): raise ValueError("No completed local adapter. Train it first.")
    if use_adapter and not hasattr(MODEL,"peft_config"):
        from peft import PeftModel
        meta=json.loads((ADAPTER/"training_manifest.json").read_text(encoding="utf-8"))
        if meta.get("revision")!=sc.REVISION or meta.get("model")!="Qwen/Qwen3-4B":raise ValueError("Adapter base revision mismatch")
        import hashlib
        if hashlib.sha256((ADAPTER/"adapter_model.safetensors").read_bytes()).hexdigest()!=meta.get("adapter_sha256"):raise ValueError("Adapter weight hash mismatch")
        MODEL=PeftModel.from_pretrained(MODEL,str(ADAPTER),is_trainable=False).eval()
    x=TOKENIZER(sc.rendered(TOKENIZER,messages),return_tensors="pt",add_special_tokens=False).to(MODEL.device)
    n=x["input_ids"].shape[1]
    if n>sc.MAX_INPUT: raise ValueError("Input exceeds 6000 tokens.")
    max_new = 768 if task == "journey" else sc.MAX_NEW
    torch.cuda.synchronize(); started=time.perf_counter()
    with (MODEL.disable_adapter() if hasattr(MODEL,"peft_config") and not use_adapter else nullcontext()), torch.inference_mode(): y=MODEL.generate(**x,max_new_tokens=max_new,do_sample=False,pad_token_id=TOKENIZER.eos_token_id)
    torch.cuda.synchronize()
    raw=TOKENIZER.decode(y[0,n:],skip_special_tokens=True).strip()
    result=journey.parse(raw) if task=="journey" else social.parse(raw) if task=="narrative" else parse_output(raw,task)
    result.update(input_tokens=n,output_tokens=int(y.shape[1]-n),seconds=round(time.perf_counter()-started,2),messages=messages,adapter=use_adapter)
    if task == "journey":
        result.update(max_new_tokens=max_new, reached_token_limit=result["output_tokens"] >= max_new)
        if not result["valid"]:
            print(f"[journey] INVALID {result['parse_error']} | tokens {result['output_tokens']}/{max_new}", flush=True)
    return result

def parse_output(raw,task):
    obj=None
    try:
        cleaned=re.sub(r"^\x60\x60\x60(?:json)?\s*","",raw,flags=re.I)
        cleaned=re.sub(r"\s*\x60\x60\x60$","",cleaned)
        obj=json.loads(cleaned)
    except ValueError: pass
    valid=isinstance(obj,dict) and isinstance(obj.get("justification"),str)
    value=obj.get({"revision":"decision","generation":"hypotheses","ranking":"ranking"}[task]) if valid else None
    if task=="revision": valid=valid and value in ("A","B","C","HOLD")
    elif task=="generation": valid=valid and isinstance(value,list) and 1<=len(value)<=5 and all(isinstance(x,str) and x.strip() for x in value) and len({x.strip().casefold() for x in value})==len(value)
    else: valid=valid and isinstance(value,list) and len(value)==3 and all(isinstance(x,str) for x in value) and set(value)==set("ABC")
    return {"raw":raw,"decision":value if valid and task=="revision" else None,"alternatives":value if valid and task!="revision" else None,"valid":bool(valid),"justification":obj["justification"] if valid else "Output did not match the requested schema."}

class Handler(BaseHTTPRequestHandler):
    def respond(self,status,body,ctype):
        self.send_response(status); self.send_header("Content-Type",ctype); self.send_header("Cache-Control","no-store"); self.send_header("X-Content-Type-Options","nosniff"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def json(self,status,obj): self.respond(status,json.dumps(obj,ensure_ascii=False).encode(),"application/json; charset=utf-8")
    def do_GET(self):
        self.path = urlsplit(self.path).path
        if self.headers.get("Host")!="127.0.0.1:8765": self.json(403,{"error":"Use the local IP address"});return
        if self.path=="/": self.respond(200,PAGE.read_bytes(),"text/html; charset=utf-8")
        elif self.path=="/journey": self.respond(200,Path(__file__).with_name("journey.html").read_bytes(),"text/html; charset=utf-8")
        elif self.path=="/legacy": self.respond(200,LEGACY.read_bytes(),"text/html; charset=utf-8")
        elif self.path=="/health": self.json(200,{"ready":True,"model_loaded":MODEL is not None,"adapter_ready":(ADAPTER/"training_manifest.json").is_file(),"brave_ready":bool(os.environ.get("BRAVE_SEARCH_API_KEY"))})
        elif self.path=="/training-status":
            folder=ret.ROOT/"outputs"/"foresight_training"
            def load(path,default):
                return json.loads(path.read_text(encoding="utf-8")) if path.is_file() else default
            try:
                progress=load(folder/"training_progress.json",[])
                manifest=load(ADAPTER/"training_manifest.json",None)
                evaluation=load(folder/"evaluation_metrics.json",None)
                self.json(200,{"progress":progress[-100:],"manifest":manifest,"evaluation":evaluation})
            except (OSError,ValueError):
                self.json(503,{"error":"Training status temporarily unavailable"})
        else:self.json(404,{"error":"Not found"})
    def do_POST(self):
        if self.path not in ("/infer","/retrieve","/social","/narrative","/ledger","/journey-model"): self.json(404,{"error":"Not found"});return
        if self.headers.get("Host")!="127.0.0.1:8765": self.json(403,{"error":"Use the local IP address"});return
        if self.headers.get("Origin") not in (None,"http://127.0.0.1:8765"):
            self.json(403,{"error":"Local origin required"});return
        try:
            size=int(self.headers.get("Content-Length","0"))
            if not 0<size<=100000: raise ValueError("Invalid request size")
            b=json.loads(self.rfile.read(size))
            if not isinstance(b,dict): raise ValueError("Invalid request")
            if self.path=="/social":
                if b.get("consent") is not True:raise ValueError("Confirm sending the public query to the provider.")
                self.json(200,{"posts":social.search(b.get("provider"),b.get("query"))});return
            if self.path=="/ledger":
                neural=b.get("neural",False)
                with LOCK: result=narrative.ledger(b.get("posts"),neural)
                self.json(200,result);return
            if self.path=="/journey-model":
                ids=b.get("source_ids",[])
                if not isinstance(ids,list) or len(ids)>3 or not all(isinstance(i,str) for i in ids) or len(set(ids))!=len(ids):raise ValueError("Select at most three unique references.")
                with SOURCE_LOCK:
                    if any(i not in SOURCE_CACHE for i in ids):raise ValueError("Reference expired; retrieve again.")
                    refs=[SOURCE_CACHE[i] for i in ids]
                with LOCK:
                    msg,known=journey.messages(b,refs)
                    result=journey.run_with_retry(infer,msg)
                result["unknown_refs"]=[i for i in result["refs"] if i not in known]
                result["refs"]=[i for i in result["refs"] if i in known]
                self.json(200,result);return
            if self.path=="/narrative":
                if type(b.get("guided")) is not bool:raise ValueError("Choose standard or guided.")
                with LOCK:
                    msg=social.messages(b,b["guided"])
                    result=infer(msg,"narrative",False)
                self.json(200,result);return
            if self.path=="/retrieve":
                query=b.get("query","")
                if not isinstance(query,str) or not 1<=len(query.strip())<=300:raise ValueError("Enter a search query of at most 300 characters.")
                scope=b.get("scope","local")
                if scope=="local":
                    corpus,warnings=ret.corpus(); rows=ret.search_local(query,corpus)
                elif scope in ("wikipedia","brave"):
                    if b.get("consent") is not True:raise ValueError("Confirm sending the public query to the selected provider.")
                    rows=ret.web_search(query,scope);warnings=[]
                else:raise ValueError("Unknown retrieval scope")
                with SOURCE_LOCK:
                    for row in rows:SOURCE_CACHE[row["id"]]=row
                    while len(SOURCE_CACHE)>1000:SOURCE_CACHE.pop(next(iter(SOURCE_CACHE)))
                self.json(200,{"sources":rows,"warnings":warnings});return
            if type(b.get("guided")) is not bool:raise ValueError("Choose standard or guided.")
            task=b.get("task","revision")
            msg=build_messages(b,b["guided"]) if task=="revision" else build_hypothesis(b,b["guided"])
            ids=b.get("source_ids",[])
            if not isinstance(ids,list) or len(ids)>3 or not all(isinstance(i,str) for i in ids) or len(set(ids))!=len(ids):raise ValueError("Select at most three unique sources.")
            with SOURCE_LOCK:
                if any(i not in SOURCE_CACHE for i in ids):raise ValueError("Source expired. Retrieve again.")
                selected=[SOURCE_CACHE[i] for i in ids]
            use_adapter=b.get("adapter",False)
            if type(use_adapter) is not bool:raise ValueError("Invalid adapter flag")
            msg=ret.attach(msg,selected)
            with LOCK: result=infer(msg,task,use_adapter)
            result.update(ret.cited_sources(result["raw"],selected))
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
