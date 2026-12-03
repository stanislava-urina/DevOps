from pathlib import Path
import tempfile
import zipfile


def inspect_zip(archive: str) -> tuple[int, int, str | None]:
  count = 0
  total_size = 0
  max_size = -1
  largest_name = None

  with zipfile.ZipFile(archive, "r") as zf:
    for info in zf.infolist():
      if info.is_dir():
        continue
      if info.filename.lower().endswith(".turn"):
        count += 1
        size = info.file_size
        total_size += size
        if size > max_size or (
            size == max_size
            and (largest_name is None or info.filename < largest_name)
        ):
          max_size = size
          largest_name = info.filename

  if count == 0:
    return (0, 0, None)

  return (count, total_size, largest_name)


if __name__ == "__main__":
  with tempfile.NamedTemporaryFile(suffix=".zip", delete=False) as tmp:
    tmp_name = tmp.name

  with zipfile.ZipFile(tmp_name, "w") as zf:
    zf.writestr("a.turn", b"12345")  # 5 байт
    zf.writestr("deep/b.turn", b"12345678")  # 8 байт
    zf.writestr("notes.txt", b"ignore")  # не подходит

  res = inspect_zip(tmp_name)
  print("Результат inspect_zip:", res)
  assert res == (2, 13, "deep/b.turn")
  Path(tmp_name).unlink(missing_ok=True)

