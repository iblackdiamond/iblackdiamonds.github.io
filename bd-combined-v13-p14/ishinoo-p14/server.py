"""
Minimal static file server for afterglow-web, plus a log sink.

No auth, no session cookies -- just serves files. The one dynamic route is
/ag_log?m=..., which the exploit page beacons its "probe ..." lines to so the
report survives even if the console wedges mid-probe: it is appended to
afterglow-probe.log next to this script and echoed to this window.
"""
import os, sys
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlparse, parse_qs

MIME = {
    ".html": "text/html; charset=utf-8",
    ".js":   "application/javascript; charset=utf-8",
    ".css":  "text/css; charset=utf-8",
    ".bin":  "application/octet-stream",
    ".png":  "image/png",
    ".appcache": "text/cache-manifest; charset=utf-8",
    ".json": "application/json; charset=utf-8",
    ".svg":  "image/svg+xml",
}

HERE = os.path.dirname(os.path.abspath(__file__))
LOGFILE = os.path.join(HERE, "afterglow-probe.log")


class Handler(SimpleHTTPRequestHandler):
    def guess_type(self, path):
        ext = os.path.splitext(str(path))[1].lower()
        return MIME.get(ext, super().guess_type(path))

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def _beacon(self):
        q = parse_qs(urlparse(self.path).query)
        msg = (q.get("m") or [""])[0].strip()
        if msg:
            try:
                with open(LOGFILE, "a", encoding="utf-8", errors="replace") as fh:
                    fh.write(msg + "\n")
            except Exception as exc:
                print("  (log write failed: %s)" % exc, flush=True)
            print("  PS4 | " + msg, flush=True)
        self.send_response(204)
        self.end_headers()

    def do_GET(self):
        if urlparse(self.path).path.rstrip("/") == "/ag_log":
            return self._beacon()
        super().do_GET()

    def log_message(self, fmt, *args):
        pass  # quiet


def _local_ip():
    import socket
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        try:
            s.connect(("8.8.8.8", 80))
            return s.getsockname()[0]
        except Exception:
            return "127.0.0.1"


if __name__ == "__main__":
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8000
    server = ThreadingHTTPServer(("0.0.0.0", port), partial(Handler, directory=HERE))
    ip = _local_ip()
    try:
        open(LOGFILE, "w").close()          # fresh log per run
    except Exception:
        pass
    print(f"\n  PS4 URL:  http://{ip}:{port}/\n")
    print(f"  Probe log: {LOGFILE}")
    print("  Serving. Press Ctrl+C to stop.\n")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
