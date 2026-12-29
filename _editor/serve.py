"""Loopback-only preview and homepage editing. Run with uv run _editor/serve.py."""
import re
from tempfile import NamedTemporaryFile
from threading import Lock
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parent.parent
ADDRESS = ("127.0.0.1", 8765)
HOST = "%s:%d" % ADDRESS


WRITE_LOCK = Lock()
BLOCK = re.compile(r'<(h[123]|p)\b[^>]*>(.*?)</\1>', re.S)
INLINE = re.compile(r'(?:[^<]|</?(?:strong|em|u)>|<br>|</a>|'
                    r'<a href="(?:https?://|mailto:|/(?!/)|#)[^"<>]*"(?: rel="me")?>)*', re.I)


def update_homepage(changes):
    path = ROOT / "index.html"
    source = path.read_bytes()
    html = source.decode()
    fields = list(BLOCK.finditer(html))
    replacements = {}
    for change in changes:
        _, tag, number = change["field"].split()
        index = int(number)
        if not 0 <= index < len(fields):
            return 409
        if index in replacements:
            return 400
        match = fields[index]
        if match[1] != tag or match[2] != change["before"]:
            return 409
        after = change["after"]
        if not INLINE.fullmatch(after):
            return 400
        replacements[index] = after
    for index in sorted(replacements, reverse=True):
        start, end = fields[index].span(2)
        html = html[:start] + replacements[index] + html[end:]
    with NamedTemporaryFile(dir=ROOT, delete=False) as tmp:
        tmp.write(html.encode())
    pending = Path(tmp.name)
    try:
        pending.chmod(path.stat().st_mode)
        if path.read_bytes() != source:
            return 409
        pending.replace(path)
    finally:
        pending.unlink(missing_ok=True)
    return 204


class Editor(SimpleHTTPRequestHandler):
    def __init__(self, *args):
        super().__init__(*args, directory=str(ROOT))

    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

    def send_head(self):
        if self.headers.get("Host") != HOST:
            return self.send_error(403)
        if urlsplit(self.path).path == "/":
            self.path = "/index.html"
        if urlsplit(self.path).path == "/edit":
            self.path = "/_editor/index.html"
        file = Path(self.translate_path(self.path)).resolve()
        if not file.is_file() or not (
            file in (ROOT / "index.html", ROOT / "404.html", ROOT / "_editor/index.html",
                     ROOT / "_editor/editor.mjs")
            or ROOT / "assets" in file.parents
        ):
            return self.send_error(404)
        return super().send_head()

    def do_POST(self):
        if (self.path != "/save" or self.headers.get("Host") != HOST
                or self.headers.get("Origin") != "http://" + HOST
                or self.headers.get_content_type() != "application/json"):
            return self.send_error(403)
        try:
            size = int(self.headers.get("Content-Length", "0"))
            if not 0 < size <= 512_000:
                return self.send_error(413)
            changes = json.loads(self.rfile.read(size))
            if not isinstance(changes, list) or not changes:
                return self.send_error(400)
            with WRITE_LOCK:
                status = update_homepage(changes)
        except (ValueError, KeyError, TypeError, IndexError):
            return self.send_error(400)
        self.send_response(status)
        self.end_headers()


if __name__ == "__main__":
    with ThreadingHTTPServer(ADDRESS, Editor) as server:
        print(f"Edit at http://{HOST}/edit", flush=True)
        server.serve_forever()
