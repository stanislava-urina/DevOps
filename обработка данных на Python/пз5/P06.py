import json
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import parse_qs, urlparse
import requests


def release_state(base: str, run_id: int, sha: str) -> str:
    r = requests.get(f"{base.rstrip('/')}/runs/{run_id}", timeout=5)
    if r.status_code != 200:
        return "UNKNOWN"
    run = r.json()
    if run.get("head_sha") != sha:
        return "UNKNOWN"

    status = run.get("status")
    conclusion = run.get("conclusion")

    if status in ("queued", "in_progress") and conclusion is None:
        return "WAIT"
    if status == "completed" and conclusion in ("failure", "cancelled", "timed_out"):
        return "HOLD"
    if not (status == "completed" and conclusion == "success"):
        return "UNKNOWN"

    m = requests.get(
        f"{base.rstrip('/')}/api/v1/query",
        params={"query": 'up{job="bikes"}'},
        timeout=5,
    )
    if m.status_code != 200:
        return "UNKNOWN"
    m_data = m.json()
    if m_data.get("status") != "success" or m_data.get("data", {}).get("resultType") != "vector":
        return "UNKNOWN"

    results = [
        item for item in m_data["data"].get("result", [])
        if item.get("metric", {}).get("instance") == "bikes-a"
    ]
    if len(results) != 1:
        return "UNKNOWN"

    val = results[0].get("value")
    if not isinstance(val, list) or len(val) < 2:
        return "UNKNOWN"

    if val[1] == "1":
        return "READY"
    if val[1] == "0":
        return "HOLD"
    return "UNKNOWN"


if __name__ == "__main__":
    SHA = "abc123def"

    class Handler(BaseHTTPRequestHandler):
        metrics_called = False

        def log_message(self, format, *args):
            pass

        def send_json(self, code, payload):
            body = json.dumps(payload).encode("utf-8")
            self.send_response(code)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

        def do_GET(self):
            parsed = urlparse(self.path)
            qs = parse_qs(parsed.query)

            if parsed.path == "/runs/708":
                self.send_json(200, {
                    "head_sha": SHA,
                    "status": "completed",
                    "conclusion": "success",
                })
            elif parsed.path == "/runs/709":
                self.send_json(200, {
                    "head_sha": "wrong_sha",
                    "status": "completed",
                    "conclusion": "success",
                })
            elif parsed.path == "/api/v1/query":
                Handler.metrics_called = True
                assert qs.get("query") == ['up{job="bikes"}']
                self.send_json(200, {
                    "status": "success",
                    "data": {
                        "resultType": "vector",
                        "result": [
                            {"metric": {"instance": "bikes-a"}, "value": [1700000000, "1"]},
                            {"metric": {"instance": "other"}, "value": [1700000000, "0"]},
                        ],
                    },
                })

    server = HTTPServer(("127.0.0.1", 0), Handler)
    base = f"http://127.0.0.1:{server.server_address[1]}"
    threading.Thread(target=server.serve_forever, daemon=True).start()

    assert release_state(base, 709, SHA) == "UNKNOWN"
    assert Handler.metrics_called is False
    assert release_state(base, 708, SHA) == "READY"
    assert Handler.metrics_called is True

    server.shutdown()
    print("Задача 6: ОК")