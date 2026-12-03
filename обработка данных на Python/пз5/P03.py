from pathlib import Path


def events(path: str) -> list[str]:
  p = Path(path)
  if not p.exists():
    raise FileNotFoundError(f"Файл не найден: {path}")

  seen = set()
  result = []

  with open(p, "r", encoding="utf-8") as f:
    for line in f:
      stripped = line.strip()
      if stripped.startswith("ROLL:"):
        msg = stripped[len("ROLL:") :].strip()
        if msg and msg not in seen:
          seen.add(msg)
          result.append(msg)

  return result

try:
  events("non_existent_events.txt")
except FileNotFoundError:
  print("Ошибка отсутствия файла обработана верно!")