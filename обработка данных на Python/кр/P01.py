from pathlib import Path


def sidecars(path: str) -> tuple[str, str]:
  p = Path(path)
  p1 = p.with_suffix(".txt")
  p2 = p.with_name(f"{p.stem}_dice.json")
  return (p1.as_posix(), p2.as_posix())

print(sidecars("tables/dice.v2.turn"))
# ('tables/dice.v2.txt', 'tables/dice.v2_dice.json')