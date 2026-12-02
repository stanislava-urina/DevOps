def clean_lines(path):
    with open(path, encoding="utf-8") as source:
        for line in source:
            line = line.strip()
            if line:
                yield line


print(list(clean_lines("clues.txt")))

from contextlib import closing

def first_line(path):
    with closing(clean_lines(path)) as gen:
        for line in gen:
            return line
    return None