import json
import threading
import unittest
from http.client import HTTPConnection
from http.server import ThreadingHTTPServer
from demo_lab.container_entry import ReplayHandler

class ReplayContainerTests(unittest.TestCase):
    def setUp(self):
        self.server=ThreadingHTTPServer(("127.0.0.1",0),ReplayHandler)
        self.thread=threading.Thread(target=self.server.serve_forever,daemon=True)
        self.thread.start()
    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join()
    def request(self,path,method="GET",host="127.0.0.1:8765"):
        conn=HTTPConnection("127.0.0.1",self.server.server_port,timeout=3)
        try:
            conn.request(method,path,headers={"Host":host})
            r=conn.getresponse()
            return r.status,r.read()
        finally:conn.close()
    def test_replay_is_read_only(self):
        status,body=self.request("/health")
        self.assertEqual(status,200)
        self.assertEqual(json.loads(body),{"ready":False,"model_loaded":False,"adapter_ready":False,"brave_ready":False,"mode":"replay"})
        self.assertIn(b"Investigation Studio",self.request("/")[1])
        self.assertEqual(self.request("/infer","POST")[0],403)
        self.assertEqual(self.request("/retrieve","POST")[0],403)
        self.assertEqual(self.request("/training-status")[0],404)
        self.assertEqual(self.request("/","GET","untrusted.example")[0],403)
if __name__=="__main__":unittest.main()
