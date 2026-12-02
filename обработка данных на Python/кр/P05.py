import os


def read_limit() -> int:
  val = os.environ.get("DICE_JOBS")
  if val is None:
    return 1

  val = val.strip()
  if not val.isdigit():
    raise ValueError("Допустимы только цифры от 0 до 9")

  num = int(val)
  if not (1 <= num <= 13):
    raise ValueError("Значение вне диапазона от 1 до 13")

  return num

os.environ.pop("DICE_JOBS", None)
print(read_limit() == 1)

os.environ["DICE_JOBS"] = " 03 "
print(read_limit() == 3)