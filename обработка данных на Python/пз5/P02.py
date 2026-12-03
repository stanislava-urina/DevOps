import os
from pathlib import Path


def by_section(root: str) -> dict[str, int]:
  root_path = Path(root)
  if not root_path.exists():
    raise FileNotFoundError(f"Каталог не найден: {root}")

  result = {}

  for dirpath, dirs, files in os.walk(root, followlinks=False):
    rel_path = Path(dirpath).relative_to(root_path)

    dirs[:] = [d for d in dirs if d != "training"]

    for file in files:
      if file.lower().endswith(".turn"):
        file_path = Path(dirpath) / file
        if file_path.is_symlink() or not file_path.is_file():
          continue

        key = "." if rel_path == Path(".") else rel_path.parts[0]
        result[key] = result.get(key, 0) + 1

  return result

try:
  by_section("non_existent_folder")
except FileNotFoundError:
  print("Ошибка отсутствия каталога обработана верно!")