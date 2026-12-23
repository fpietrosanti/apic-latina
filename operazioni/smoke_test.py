#!/usr/bin/env python3
from pathlib import Path
import threading,urllib.request,urllib.error,sys
from http.server import ThreadingHTTPServer
from serve import Handler
srv=ThreadingHTTPServer(('127.0.0.1',0),Handler)
threading.Thread(target=srv.serve_forever,daemon=True).start()
base=f'http://127.0.0.1:{srv.server_address[1]}'
routes={'/':'Associazione Pontina Italo-Cinese','/missione.html':'La nostra missione','/chi-siamo.html':'Chi siamo','/progetti.html':'I nostri progetti','/roadmap.html':'Roadmap','/cinesi-a-latina':'851','/comunita.html':'WeChat','/progetti/capodanno.html':'Contribuisci a realizzare questo progetto'}
try:
    for route,marker in routes.items():
        with urllib.request.urlopen(base+route,timeout=5) as r:
            assert r.status==200 and marker in r.read().decode('utf-8'),route
    try:urllib.request.urlopen(base+'/progetti/osservatorio.html',timeout=5);raise RuntimeError('Removed route unexpectedly available')
    except urllib.error.HTTPError as e:assert e.code==404
    print(f'OK: {len(routes)} HTTP routes and removed route returns 404')
finally:srv.shutdown();srv.server_close()
