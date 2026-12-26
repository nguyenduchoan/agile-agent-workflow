"""Run all domain + control tests and serve every UI resource on loopback."""
from http.client import HTTPConnection
from http.server import SimpleHTTPRequestHandler, HTTPServer
from pathlib import Path
import subprocess
from threading import Thread
from xml.etree import ElementTree

app = Path(__file__).resolve().parents[1]
subprocess.run(["node", "--check", "main.mjs"], cwd=app, check=True)
subprocess.run(["node", "--test", "tests/book.test.mjs", "tests/ui.test.mjs"], cwd=app, check=True)


class Static(SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=str(app), **kwargs)

    def log_message(self, *args):
        pass


assets = {
    "text/html": ["/"],
    "text/css": ["/style.css"],
    "image/svg+xml": ["/journal.svg", "/tree.svg", "/landscape.svg"],
    "text/javascript": ["/main.mjs", "/book.mjs", "/storage.mjs", "/ui.mjs"],
}

with HTTPServer(("127.0.0.1", 0), Static) as server:
    thread = Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        for expected, paths in assets.items():
            for path in paths:
                conn = HTTPConnection(*server.server_address, timeout=3)
                conn.request("GET", path)
                res = conn.getresponse()
                content = res.read()
                conn.close()
                mime = res.headers.get_content_type().replace("application/javascript", "text/javascript")
                if not content or res.status != 200 or mime != expected:
                    raise RuntimeError((path, res.status, mime))
                if mime == "image/svg+xml":
                    ElementTree.fromstring(content)
    finally:
        server.shutdown()
        thread.join()
print("HTTP loopback · 9 resources OK")
