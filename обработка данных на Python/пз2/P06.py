from itertools import groupby

def mood_runs(moods):
    for key, group in groupby(moods):
        count = sum(1 for _ in group)
        yield (key, count)

moods = iter(["спит", "спит", "орёт", "ест", "ест", "спит"])
print(list(mood_runs(moods)))
# [("спит", 2), ("орёт", 1), ("ест", 2), ("спит", 1)]