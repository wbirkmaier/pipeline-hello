import json
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

GREETING = "Hello, world!"


def route(path, ready):
    if path == "/":
        return 200, {"message": GREETING}
    if path == "/livez":
        return 200, {"alive": True}
    if path == "/readyz":
        return (200 if ready else 503), {"ready": ready}
    return 404, {"error": "not found"}


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        ready = not Path("/tmp/hello-paused").exists()
        status, payload = route(self.path, ready)
        body = json.dumps(payload).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
