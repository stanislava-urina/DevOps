import requests


def first_seen(base: str) -> list[int]:
    seen = set()
    result = []
    params = None
    while True:
        r = requests.get(f"{base.rstrip('/')}/feed", params=params, timeout=5)
        r.raise_for_status()
        data = r.json()
        for item in data.get("items", []):
            item_id = item["id"]
            if item_id not in seen:
                seen.add(item_id)
                result.append(item_id)
        next_cursor = data.get("next_cursor")
        if next_cursor is None:
            break
        params = {"cursor": next_cursor}
    return result


if __name__ == "__main__":
    from unittest.mock import Mock, patch

    pages = {
        None: {
            "items": [{"id": 18}, {"id": 19}, {"id": 18}],
            "next_cursor": "c1",
        },
        "c1": {
            "items": [],
            "next_cursor": "c2",
        },
        "c2": {
            "items": [{"id": 19}, {"id": 20}, {"id": 18}],
            "next_cursor": None,
        },
    }

    def fake_get(url, params=None, timeout=5):
        cursor = params.get("cursor") if params else None
        resp = Mock()
        resp.status_code = 200
        resp.raise_for_status = Mock()
        resp.json.return_value = pages[cursor]
        return resp

    with patch(f"{__name__}.requests.get", side_effect=fake_get):
        assert first_seen("http://localhost:8000") == [18, 19, 20]

    print("Задача 3: ОК")