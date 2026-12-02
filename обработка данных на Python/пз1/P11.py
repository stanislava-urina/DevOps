values = iter([3, -1, 4])
total = sum(values)
count = len(list(values))
'''Выдало 1, потому что iter выдает элементы по одному
то есть сначала суммой мы забираем каждый элемент, а потом тот итератор уже пуст'''

from collections.abc import Iterable


def energy_report(values: Iterable[int]) -> tuple[int, int, float | None]:
    ct = 0
    total = 0
    for v in values:
        ct += 1
        total += v
    if ct == 0:
        return (0, 0, None)
    average = total / ct
    return (ct, total, average)

stream = iter([3, -1, 4])
print(energy_report(stream))   # (3, 6, 2.0)
print(list(stream))            # []

print(energy_report(iter([])))       # (0, 0, None)
print(energy_report(x for x in [0, 0]))  # (2, 0, 0.0)