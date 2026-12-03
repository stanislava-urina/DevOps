import os
from pathlib import Path


def rename_batch(root: str, apply: bool = False) -> list[tuple[str, str]]:
  root_path = Path(root)
  if not root_path.exists():
    raise FileNotFoundError(f"Каталог не найден: {root}")

  entries = sorted(os.listdir(root_path))
  plan = []

  for entry in entries:
    file_path = root_path / entry
    if file_path.is_file() and not file_path.is_symlink():
      if entry.lower().endswith(".turn") and not entry.startswith("dice-"):
        new_name = f"dice-{entry}"
        plan.append((entry, new_name))

  for _, new_name in plan:
    if (root_path / new_name).exists():
      raise FileExistsError(f"Файл назначения уже занят: {new_name}")

  if apply:
    for old_name, new_name in plan:
      (root_path / old_name).rename(root_path / new_name)

  return plan

try:
  rename_batch("non_existent_dir")
except FileNotFoundError:
  print("Ошибка отсутствия каталога обработана верно!")