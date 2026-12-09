"""Local-only development server. Run: python3 -m prototype.server --dev-tools"""
import argparse
import json
import sqlite3
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlparse

from .game import Game, GameError, ROOT, catalogue

STATIC=Path(__file__).parent/'static'

def handler(game):
    class Handler(BaseHTTPRequestHandler):
        def send(self,status,body,content_type='application/json'):
            data=json.dumps(body).encode() if content_type=='application/json' else body
            self.send_response(status)
            self.send_header('Content-Type', content_type)
            self.send_header('Content-Length',str(len(data)))
            self.send_header('Cache-Control','no-store')
            self.send_header('X-Content-Type-Options','nosniff')
            self.send_header('Content-Security-Policy',"default-src 'self'; script-src 'self'; style-src 'self' 'unsafe-inline'; img-src 'self' data:; connect-src 'self'; frame-ancestors 'none'; base-uri 'none'")
            self.end_headers()
            self.wfile.write(data)

        def trusted_host(self):
            port=self.server.server_port
            return self.headers.get('Host') in [f'localhost:{port}',f'127.0.0.1:{port}']

        def do_GET(self):
            if not self.trusted_host(): return self.send(403,{'error':'Local host required.'})
            path=urlparse(self.path).path
            try:
                if path=='/api/state': return self.send(200,game.transact())
                if path=='/api/catalogue': return self.send(200,catalogue())
                files={'/':('index.html','text/html; charset=utf-8'),'/app.js':('app.js','text/javascript'),'/style.css':('style.css','text/css'),'/hearthmeadow.svg':('hearthmeadow.svg','image/svg+xml')}
                if path not in files: return self.send(404,{'error':'Not found.'})
                name,kind=files[path]
                self.send(200,(STATIC/name).read_bytes(),kind)
            except sqlite3.OperationalError:
                self.send(503,{'error':'Save is busy. Please retry.'})

        def do_POST(self):
            if not self.trusted_host() or self.headers.get('X-Prototype-Request')!='1':
                return self.send(403,{'error':'Local application request required.'})
            origin=self.headers.get('Origin')
            if origin and origin != f"http://{self.headers.get('Host')}":
                return self.send(403,{'error':'Origin mismatch.'})
            if self.path!='/api/action': return self.send(404,{'error':'Not found.'})
            try:
                length=int(self.headers.get('Content-Length','0'))
                if not 0<length<=16384: raise ValueError()
                body=json.loads(self.rfile.read(length))
                if not isinstance(body,dict) or not isinstance(body.get('payload',{}),dict): raise ValueError()
                if not isinstance(body.get('operation'),str): raise ValueError()
                self.send(200,game.transact(body['operation'],body.get('payload',{}),body.get('request_id')))
            except (ValueError,TypeError):
                self.send(400,{'error':'Invalid request.'})
            except GameError as error:
                self.send(409,{'error':str(error)})
            except sqlite3.OperationalError:
                self.send(503,{'error':'Save is busy. Please retry.'})

        def log_message(self,fmt,*args):
            if not args or str(args[1])!='200': super().log_message(fmt,*args)
    return Handler

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port',type=int,default=8765)
    parser.add_argument('--dev-tools',action='store_true',help='Enable test clock; uses a separate demo save by default.')
    parser.add_argument('--db',type=Path,help='SQLite save path.')
    args=parser.parse_args()
    path=args.db or ROOT/'.runtime'/('demo.sqlite3' if args.dev_tools else 'game.sqlite3')
    game=Game(path,dev_tools=args.dev_tools)
    server=ThreadingHTTPServer(('127.0.0.1',args.port),handler(game))
    print(f'Aetherdungeon: http://127.0.0.1:{server.server_port}',flush=True)
    print(f'Save: {path} | test clock: {args.dev_tools}',flush=True)
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()

if __name__=='__main__': main()
