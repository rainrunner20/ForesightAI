"""Container-only entrypoint; keeps native inference and research source unchanged."""
import argparse
from http.server import ThreadingHTTPServer
from demo_lab import server

class ReplayHandler(server.Handler):
    """Read-only replay server. No model execution, retrieval, or private mounts."""
    def do_GET(self):
        if self.headers.get("Host")!="127.0.0.1:8765":
            self.json(403,{"error":"Use http://127.0.0.1:8765"})
            return
        if self.path=="/health":
            self.json(200,{"ready":False,"model_loaded":False,"adapter_ready":False,"brave_ready":False,"mode":"replay"})
        elif self.path in ("/","/legacy"):
            super().do_GET()
        else:
            self.json(404,{"error":"Replay-only service"})
    def do_POST(self):
        self.json(403,{"error":"Replay-only service; use the GPU container for live features."})

def gpu_preflight():
    import torch
    import transformers, accelerate, bitsandbytes, peft, pypdf
    if not torch.cuda.is_available():
        raise RuntimeError("CUDA unavailable inside container. Enable Docker Desktop WSL2 NVIDIA GPU support or use replay.")
    print("GPU:",torch.cuda.get_device_name(0), "Torch:",torch.__version__, "Transformers:",transformers.__version__, "PEFT:",peft.__version__, "bitsandbytes:",bitsandbytes.__version__,flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("mode",choices=["replay","gpu","preflight"])
    a=p.parse_args()
    if a.mode in ("gpu","preflight"):gpu_preflight()
    if a.mode=="preflight":return
    # Container bridge requires an all-interface listener *inside* the container.
    # Compose publishes only the host loopback address; Handler checks Host/Origin.
    handler=ReplayHandler if a.mode=="replay" else server.Handler
    with ThreadingHTTPServer(("0.0.0.0",8765),handler) as http:
        print("ForesightAI",a.mode,"container · open http://127.0.0.1:8765 on host",flush=True)
        try:http.serve_forever()
        except KeyboardInterrupt:pass
if __name__=="__main__":main()
