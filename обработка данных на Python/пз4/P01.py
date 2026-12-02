def count_coins(path):
    total = 0
    with open(path, encoding="utf-8") as file:
        for line in file:
            if line.strip():
                total += int(line)
    return total


try:
    print(count_coins("coins.txt"))
except FileNotFoundError:
    print("Файл не найден")
except ValueError:
    print("В файле обнаружено некорректное число")


file = open("coins.txt", encoding="utf-8")
for line in file:
    pass
file.close()
print(file.closed)


file = open("coins.txt", encoding="utf-8")
try:
    with file:
        int("ой")
except ValueError:
    print("Ошибка преобразования числа")
print(file.closed)