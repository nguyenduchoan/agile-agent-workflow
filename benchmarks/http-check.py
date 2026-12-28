"""Check loopback serving and local assets without making browser claims."""
import argparse
from functools import partial
from html.parser import HTMLParser
from http.server import HTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
import re
from threading import Thread
from urllib.request import build_opener, ProxyHandler

HERE = Path(__file__).resolve().parent


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.paths = {"index.html"}

    def handle_starttag(self, tag, attrs):
        for key, value in attrs:
            if key == "id":
                if value in self.ids:
                    raise ValueError("Duplicate element: " + value)
                self.ids.add(value)
            if key in ("href", "src") and not value.startswith("#"):
                self.paths.add(value)


class QuietServer(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--version", choices=("2.4", "2.5"), default="2.4")
    current = parser.parse_args().version == "2.5"
    root = HERE / ("v25/mvp/app/public" if current else "trials/mvp/app")
    selector = "byId" if current else "el"
    page = Page()
    page.feed((root / "index.html").read_text(encoding="utf-8"))
    for file in root.iterdir():
        if file.suffix == ".mjs":
            code = file.read_text(encoding="utf-8")
            page.paths.update(re.findall(r"""from ['"]\./([^'"]+)['"]""", code))
            missing = set(re.findall(r"\b" + selector + r"""\(['"]([\w-]+)['"]\)""", code)) - page.ids
            if missing:
                raise ValueError(f"Missing elements in page: {missing}")
        if file.suffix == ".css":
            page.paths.update(re.findall(r"""url\(['"]?([^'")]+)""", file.read_text(encoding="utf-8")))
    get = build_opener(ProxyHandler({})).open
    with HTTPServer(("127.0.0.1", 0), partial(QuietServer, directory=str(root))) as server:
        worker = Thread(target=server.serve_forever, daemon=True)
        worker.start()
        try:
            for name in sorted(page.paths):
                path = (root / name).resolve()
                if root not in path.parents:
                    raise ValueError("Non-local asset " + name)
                with get(f"http://127.0.0.1:{server.server_port}/{name}", timeout=5) as response:
                    mime = response.headers.get_content_type()
                    if response.status != 200 or response.read() != path.read_bytes():
                        raise ValueError(name)
                    if name.endswith(".mjs") and mime not in ("application/javascript", "text/javascript"):
                        raise ValueError(mime)
                    print(response.status, mime, name)
        finally:
            server.shutdown()
            worker.join()


if __name__ == "__main__":
    main()
