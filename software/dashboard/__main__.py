import argparse
import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit, parse_qs
from . import snapshot

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        url = urlsplit(self.path)
        if url.path == '/':
            body = Path(__file__).with_name('index.html').read_bytes()
            self.reply(200, 'text/html; charset=utf-8', body)
        elif url.path == '/api/sample':
            try:
                q = parse_qs(url.query)
                cycle = int(q.get('cycle', ['0'])[0])
                if not 0 <= cycle <= 10**9:
                    raise ValueError('Cycle out of range')
                result = snapshot(cycle, q.get('scenario', ['normal'])[0], int(q.get('bus_off_count', ['0'])[0]))
                self.reply(200, 'application/json', json.dumps(result).encode())
            except ValueError as exc:
                self.reply(400, 'application/json', json.dumps({'error': str(exc)}).encode())
        else:
            self.reply(404, 'text/plain', b'Not found')
    def reply(self, status, mime, body):
        self.send_response(status)
        self.send_header('Content-Type', mime)
        self.send_header('Content-Length', str(len(body)))
        self.send_header('Cache-Control', 'no-store')
        self.end_headers()
        self.wfile.write(body)

def main():
    parser = argparse.ArgumentParser(description='Local simulation dashboard')
    parser.add_argument('--port', type=int, default=8765)
    args = parser.parse_args()
    with ThreadingHTTPServer(('127.0.0.1', args.port), Handler) as server:
        print(f'Open http://127.0.0.1:{server.server_port}', flush=True)
        try: server.serve_forever()
        except KeyboardInterrupt: pass

if __name__ == '__main__': main()
