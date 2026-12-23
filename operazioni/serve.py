#!/usr/bin/env python3
"""Run the static prototype on loopback; supports clean .html URLs."""
import argparse
from pathlib import Path
from http.server import ThreadingHTTPServer,SimpleHTTPRequestHandler
from urllib.parse import urlsplit
ROOT=Path(__file__).resolve().parents[1]/"site"/"dist"
class Handler(SimpleHTTPRequestHandler):
    def __init__(self,*args,**kwargs):super().__init__(*args,directory=str(ROOT),**kwargs)
    def translate_path(self,path):
        p=Path(super().translate_path(path))
        if not p.exists() and not p.suffix and p.with_suffix('.html').is_file():return str(p.with_suffix('.html'))
        return str(p)
    def list_directory(self,path):
        self.send_error(404);return None
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--port",type=int,default=8000);a=p.parse_args()
    print(f"APIC: http://127.0.0.1:{a.port}",flush=True)
    ThreadingHTTPServer(("127.0.0.1",a.port),Handler).serve_forever()
