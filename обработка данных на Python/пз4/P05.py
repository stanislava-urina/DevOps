from contextlib import ExitStack


def merge_scrolls(paths, destination):
    with ExitStack() as stack:
        files = []

        for path in paths:
            file = stack.enter_context(open(path, "r", encoding="utf-8"))
            files.append(file)

        output = stack.enter_context(open(destination, "w", encoding="utf-8"))

        for file in files:
            output.write(file.read())


with open("a.txt", "w", encoding="utf-8") as file:
    file.write("Меч +1\n")

with open("b.txt", "w", encoding="utf-8") as file:
    file.write("Печенье +2\n")

with open("all.txt", "w", encoding="utf-8") as file:
    file.write("Вчерашняя сводка\n")

merge_scrolls(["a.txt", "b.txt"], "all.txt")

with open("all.txt", encoding="utf-8") as file:
    assert file.read() == "Меч +1\nПеченье +2\n"


merge_scrolls([], "all.txt")

with open("all.txt", encoding="utf-8") as file:
    assert file.read() == ""


with open("a.txt", "w", encoding="utf-8") as file:
    file.write("Первый свиток")

with open("all.txt", "w", encoding="utf-8") as file:
    file.write("Старая сводка")

try:
    merge_scrolls(["a.txt", "missing.txt"], "all.txt")
except FileNotFoundError:
    pass

with open("all.txt", encoding="utf-8") as file:
    assert file.read() == "Старая сводка"


with open("empty.txt", "w", encoding="utf-8") as file:
    pass

with open("no_newline.txt", "w", encoding="utf-8") as file:
    file.write("Без переноса")

merge_scrolls(["empty.txt", "no_newline.txt"], "all.txt")

with open("all.txt", encoding="utf-8") as file:
    assert file.read() == "Без переноса"

print("Все проверки пройдены")