coins = (x for x in [5, 10, 20])
assistant = iter(coins)
print(next(assistant))
print(sum(coins))
print(list(assistant))

'''
5
30
[]
При первом вызове будет выдан 5, после останется только 10 и 20
 в массиве поэтому при сумме будет 10+20
 а потом уже ничего не останется
'''

def loot_report(items):
    ct = 0
    ss = 0
    for i in items:
        ct += 1
        ss += i
    return (ct, ss)

print(loot_report(iter([5, 10, 20]))) # (3, 35)
print(loot_report(x * 2 for x in range(3))) # (3, 6)
print(loot_report(iter([]))) # (0, 0)