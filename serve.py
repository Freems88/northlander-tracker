#!/usr/bin/env python3
"""Local live server for the Northlander tracker.

Run:  python3 serve.py   then open http://localhost:8765
It serves index.html and relays Ontario Northland's public GTFS feeds
(their server sends no CORS headers, so a browser page can't read them directly).
"""
import http.server, os, time, urllib.request

PORT = 8765
BASE = "https://ontarionorthland.tmix.se"
FEEDS = {"vehicleupdates", "tripupdates", "alerts"}
HERE = os.path.dirname(os.path.abspath(__file__))
_cache = {}

def get(url, ttl):
    hit = _cache.get(url)
    if hit and time.time() - hit[0] < ttl:
        return hit[1]
    req = urllib.request.Request(url, headers={"User-Agent": "northlander-tracker-prototype"})
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read()
    _cache[url] = (time.time(), body)
    return body

class H(http.server.BaseHTTPRequestHandler):
    def send(self, code, body, ctype):
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?")[0]
        try:
            if path in ("/", "/index.html"):
                with open(os.path.join(HERE, "index.html"), "rb") as f:
                    return self.send(200, f.read(), "text/html; charset=utf-8")
            if path.startswith("/feed/") and path.endswith(".pb") and path[6:-3] in FEEDS:
                return self.send(200, get(f"{BASE}/gtfs-realtime/{path[6:-3]}.pb", 10), "application/octet-stream")
            if path in ("/vendor/leaflet/leaflet.js", "/vendor/leaflet/leaflet.css", "/og.png"):
                ctype = {"js": "text/javascript", "css": "text/css", "png": "image/png"}[path.rsplit(".", 1)[1]]
                with open(os.path.join(HERE, path.lstrip("/")), "rb") as f:
                    return self.send(200, f.read(), ctype)
            if path == "/gtfs.zip":
                return self.send(200, get(f"{BASE}/gtfs/gtfs.zip", 6 * 3600), "application/zip")
            self.send(404, b"not found", "text/plain")
        except Exception as e:
            self.send(502, str(e).encode(), "text/plain")

    def log_message(self, *a):
        pass

if __name__ == "__main__":
    print(f"Northlander tracker on http://localhost:{PORT}  (Ctrl+C to stop)")
    http.server.ThreadingHTTPServer(("127.0.0.1", PORT), H).serve_forever()
