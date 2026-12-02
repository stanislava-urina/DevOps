passports = {True: "утка", 1: "гусь", 1.0: "дракон"}
print(len(passports))
print(passports[True])
'''
выведет 1 т.к. True соответствует 1, 1 тоже == 1, как и 1.0 == 1
то есть оно каждый раз просто перезаписывается и т.к. дракон последний,
то он последним и записан'''

def typed_counts(values) -> dict:
    dict = {}
    for i in values:
        key = (type(i), i)
        if key not in dict:
            dict[key] = 0
        dict[key] += 1
    return

result = typed_counts([True, 1, 1.0, "1", False, 0, True])
print(result)
# {
#   (bool, True): 2,
#   (int, 1): 1,
#   (float, 1.0): 1,
#   (str, "1"): 1,
#   (bool, False): 1,
#   (int, 0): 1,
# }
print(len(result))  # 6

'''Python сначала сравнивает хеши (число для быстрого поиска),
а потом обязательно проверяет равенство через ==.
Только если и хеш совпал, и == вернул True, ключи считаются одинаковыми.'''