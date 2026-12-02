from itertools import islice

def batches(items, size):
    if size <= 0:
        raise ValueError("Пупупу, а отрицательный размер быть не может")
    it = iter(items)
    while True:
        u = tuple(islice(it, size))
        if not u:
            return
        yield u

print(list(batches(iter([1, 2, 3, 4, 5]), 2)))
# [(1, 2), (3, 4), (5,)]
print(list(batches([None, 0, None], 2)))
# [(None, 0), (None,)]
source = iter([10, 20, 30])
print(next(batches(source, 2))) # (10, 20)
print(next(source)) # 30