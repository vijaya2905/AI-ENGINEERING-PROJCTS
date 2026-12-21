"""Run a local-only SkillMap Studio web server using Python's standard library."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import argparse
import json
from analyzer import analyze

WEB = Path(__file__).resolve().parent / "web"
ASSETS = {"/": ("index.html", "text/html; charset=utf-8"),
          "/styles.css": ("styles.css", "text/css; charset=utf-8"),
          "/app.js": ("app.js", "application/javascript; charset=utf-8")}
MAX_REQUEST = 300_000

class Handler(BaseHTTPRequestHandler):
    def log_message(self, format, *args):
        # Do not log submitted text, URLs or request bodies.
        pass

    def respond(self, code, content, kind):
        self.send_response(code)
        self.send_header("Content-Type", kind)
        self.send_header("Content-Length", str(len(content)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Content-Security-Policy", "default-src 'self'; base-uri 'none'; object-src 'none'; frame-ancestors 'none'")
        self.end_headers()
        self.wfile.write(content)

    def json_response(self, code, value):
        self.respond(code, json.dumps(value).encode("utf-8"), "application/json; charset=utf-8")

    def do_GET(self):
        if self.path not in ASSETS:
            self.json_response(404, {"error": "Not found."})
            return
        filename, kind = ASSETS[self.path]
        self.respond(200, (WEB / filename).read_bytes(), kind)

    def do_POST(self):
        if self.path != "/api/analyze":
            self.json_response(404, {"error": "Not found."})
            return
        if self.headers.get_content_type() != "application/json":
            self.json_response(415, {"error": "Use application/json."})
            return
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= MAX_REQUEST:
                self.json_response(413, {"error": "Input is empty or too large."})
                return
            data = json.loads(self.rfile.read(size))
            if not isinstance(data, dict):
                raise ValueError("Send a JSON object.")
            result = analyze(data.get("profile"), data.get("job"), data.get("custom_skills", []))
        except (ValueError, UnicodeError, RecursionError) as exc:
            self.json_response(400, {"error": str(exc) or "Invalid input."})
            return
        self.json_response(200, result)

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", type=int, default=8000)
    args = parser.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"SkillMap Studio is running at http://127.0.0.1:{args.port}", flush=True)
    print("Open this address in your browser. Press Ctrl+C to stop.", flush=True)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer stopped.")
    finally:
        server.server_close()

if __name__ == "__main__":
    main()
