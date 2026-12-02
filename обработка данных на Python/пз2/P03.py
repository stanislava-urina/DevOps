def loot_stream(items):
    if not items:
        raise ValueError("Пустой лудобокс")
    i = 0
    n = 1
    while True:
        yield (n, items[i])
        n += 1
        i = (i + 1) % len(items)

from itertools import islice
g = loot_stream(("меч", "утка"))
print(list(islice(g, 5)))
# [(1, "меч"), (2, "утка"), (3, "меч"),
# (4, "утка"), (5, "меч")]
next(g) # (6, "утка")
