from http.server import BaseHTTPRequestHandler, HTTPServer
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")))
from labs.operations import metrics
class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path != "/metrics":
            self.send_error(404); return
        body = metrics(100, 3, .12).encode()
        self.send_response(200); self.send_header("Content-Type","text/plain; version=0.0.4")
        self.end_headers(); self.wfile.write(body)
if __name__ == "__main__":
    HTTPServer(("0.0.0.0", 8000), Handler).serve_forever()
