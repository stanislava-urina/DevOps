import asyncio
from collections import defaultdict
import hashlib
from pathlib import Path
import tempfile


def _calc_sha256(path: str) -> str:
  sha = hashlib.sha256()
  with open(path, "rb") as f:
    while True:
      block = f.read(65536)
      if not block:
        break
      sha.update(block)
  return sha.hexdigest()


async def duplicates(paths: list[str], limit: int) -> list[list[str]]:
  if not isinstance(limit, int) or limit < 1:
    raise ValueError("Лимит должен быть целым числом >= 1")

  if not paths:
    return []

  sem = asyncio.Semaphore(limit)

  async def process_file(path_str: str) -> tuple[str, str | None]:
    p = Path(path_str)
    if not p.exists():
      return path_str, None
    async with sem:
      h = await asyncio.to_thread(_calc_sha256, path_str)
      return path_str, h

  results = await asyncio.gather(*(process_file(p) for p in paths))

  hash_to_paths = defaultdict(list)
  for path_str, h in results:
    if h is not None:
      hash_to_paths[h].append(path_str)

  groups = []
  for p_list in hash_to_paths.values():
    if len(p_list) >= 2:
      groups.append(sorted(p_list))

  groups.sort(key=lambda g: g[0])
  return groups

if __name__ == "__main__":
  with tempfile.TemporaryDirectory() as tmpdir:
    d = Path(tmpdir)

    f1 = d / "first.turn"
    f2 = d / "copy.turn"
    f3 = d / "other.turn"

    f1.write_bytes(b"abc")
    f2.write_bytes(b"abc")
    f3.write_bytes(b"xyz")

    test_paths = [str(f1), str(f3), str(d / "missing"), str(f2)]

    res = asyncio.run(duplicates(test_paths, limit=2))
    print("Результат duplicates:", res)

    expected = [[str(f2), str(f1)]]
    assert res == expected, f"Ожидалось {expected}, но получено {res}"