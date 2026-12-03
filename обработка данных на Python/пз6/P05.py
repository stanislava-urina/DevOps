import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
import requests


def asset_size(base: str, key: str) -> int | None:
    r = requests.head(f"{base.rstrip('/')}/assets/{key}", timeout=5)
    if r.status_code == 200:
        return int(r.headers["Content-Length"])
    if r.status_code == 404:
        return None
    if r.status_code == 403:
        raise PermissionError()
    r.raise_for_status()
    return None


if __name__ == "__main__":
    class Handler(BaseHTTPRequestHandler):
        def log_message(self, format, *args):
            pass

        def do_HEAD(self):
            if self.path == "/assets/estimate.pdf":
                self.send_response(200)
                self.send_header("Content-Length", "11264")
                self.end_headers()
            elif self.path == "/assets/empty.pdf":
                self.send_response(200)
                self.send_header("Content-Length", "0")
                self.end_headers()
            elif self.path == "/assets/missing.pdf":
                self.send_response(404)
                self.end_headers()
            elif self.path == "/assets/secret.pdf":
                self.send_response(403)
                self.end_headers()

    server = HTTPServer(("127.0.0.1", 0), Handler)
    base = f"http://127.0.0.1:{server.server_address[1]}"
    threading.Thread(target=server.serve_forever, daemon=True).start()

    assert asset_size(base, "estimate.pdf") == 11264
    assert asset_size(base, "empty.pdf") is None
    assert asset_size(base, "missing.pdf") is None
    try:
        asset_size(base, "secret.pdf")
        assert False
    except PermissionError:
        pass

    server.shutdown()
    print("Задача 5: ОК")