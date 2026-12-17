"""CLI + local HTTP server (stdlib only, 127.0.0.1:10360)."""
import argparse, json, sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from . import __version__
from .core import demo, grafico_svg, size_system
from .pagina import PAGE
PORT = 10360
def health(): return {"ok": True, "agente": "ara1036", "porta": PORT}
class Handler(BaseHTTPRequestHandler):
    def log_message(self, *args): pass
    def _send(self, code, body, ctype="application/json"):
        data = body if isinstance(body, bytes) else body.encode("utf-8")
        self.send_response(code); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(data))); self.end_headers(); self.wfile.write(data)
    def do_GET(self):
        if self.path == "/": self._send(200, PAGE, "text/html; charset=utf-8")
        elif self.path == "/api/health": self._send(200, json.dumps(health()))
        elif self.path == "/api/demo": self._send(200, json.dumps(demo()))
        else: self._send(404, json.dumps({"error": "not found"}))
    def do_POST(self):
        if self.path not in ("/api/size", "/api/dimensionar"):
            return self._send(404, json.dumps({"error": "not found"}))
        try:
            n = int(self.headers.get("Content-Length", 0))
            data = json.loads(self.rfile.read(n) or b"{}")
            self._send(200, json.dumps(size_system(data)))
        except (ValueError, json.JSONDecodeError) as e:
            self._send(400, json.dumps({"error": str(e)}))
def serve():
    print("ARA 1036 at http://127.0.0.1:%d" % PORT)
    ThreadingHTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
def main(argv=None):
    p = argparse.ArgumentParser(prog="ara1036", description="Solar Energy Guide (EN/PT/ES)")
    p.add_argument("--version", action="version", version="ara1036 " + __version__)
    p.add_argument("--lang", choices=["en","pt","es"], default="en")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("demo"); sub.add_parser("serve")
    g = sub.add_parser("grafico"); g.add_argument("path", nargs="?")
    s = sub.add_parser("size", aliases=["dimensionar"]); s.add_argument("file")
    args = p.parse_args(argv)
    if args.cmd == "demo": print(json.dumps(demo(), indent=2, ensure_ascii=False))
    elif args.cmd == "serve": serve()
    elif args.cmd == "grafico":
        svg = grafico_svg()
        if args.path:
            with open(args.path, "w", encoding="utf-8", newline="\n") as f: f.write(svg)
        else: sys.stdout.write(svg)
    else:
        with open(args.file, encoding="utf-8") as f: data = json.load(f)
        print(json.dumps(size_system(data), indent=2, ensure_ascii=False))
    return 0
if __name__ == "__main__": raise SystemExit(main())
