import io
import json
from urllib.parse import parse_qs, urlencode, urlparse
from urllib.request import urlopen
from unittest.mock import patch


def shortest(base: str, section: str, phrase: str) -> int | None:
    query = urlencode({"section": section, "q": phrase})
    url = f"{base.rstrip('/')}/search?{query}"
    with urlopen(url, timeout=5) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    items = data.get("items", [])
    if not items:
        return None
    best = min(items, key=lambda x: (x["minutes"], x["id"]))
    return best["id"]


if __name__ == "__main__":
    class FakeResp:
        def __init__(self, payload: dict):
            self._raw = json.dumps(payload).encode("utf-8")

        def read(self) -> bytes:
            return self._raw

        def __enter__(self):
            return self

        def __exit__(self, *args):
            pass

    def fake_urlopen(url, timeout=5):
        qs = parse_qs(urlparse(url).query)
        assert qs.get("section") == ["Сектор & Б"]
        assert qs.get("q") == ["А+В / тест"]
        return FakeResp({
            "items": [
                {"id": 20, "minutes": 18},
                {"id": 19, "minutes": 12},
                {"id": 18, "minutes": 12},
            ]
        })

    with patch(f"{__name__}.urlopen", side_effect=fake_urlopen):
        assert shortest("http://localhost:8000", "Сектор & Б", "А+В / тест") == 18

    with patch(f"{__name__}.urlopen", side_effect=lambda url, timeout=5: FakeResp({"items": []})):
        assert shortest("http://localhost:8000", "Мастерская у парка", "настройка тормозов") is None

    print("Задача 2: ОК")