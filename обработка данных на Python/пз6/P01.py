from unittest.mock import Mock, patch
import requests


def next_ticket(base: str, item_id: int) -> int | None:
    r = requests.get(f"{base.rstrip('/')}/queues/{item_id}", timeout=5)
    if r.status_code == 404:
        return None
    r.raise_for_status()
    data = r.json()
    waiting = [
        t["number"]
        for t in data.get("queue", [])
        if t.get("status") == "waiting"
    ]
    return min(waiting) if waiting else 0


if __name__ == "__main__":
    with patch("requests.get") as mock_get:
        resp_ok = Mock()
        resp_ok.status_code = 200
        resp_ok.json.return_value = {
            "queue": [
                {"number": 20, "status": "waiting"},
                {"number": 17, "status": "served"},
                {"number": 18, "status": "waiting"},
            ]
        }
        mock_get.return_value = resp_ok
        assert next_ticket("http://localhost:8000", 108) == 18

        resp_empty = Mock()
        resp_empty.status_code = 200
        resp_empty.json.return_value = {"queue": [{"number": 17, "status": "served"}]}
        mock_get.return_value = resp_empty
        assert next_ticket("http://localhost:8000", 108) == 0

        resp_404 = Mock()
        resp_404.status_code = 404
        mock_get.return_value = resp_404
        assert next_ticket("http://localhost:8000", 999) is None

    print("Задача 1: ОК")