def room_loot(items):
    count = 0
    for item in items:
        yield item
        count += 1
    return count


def raid(rooms):
    total = 0
    for room in rooms:
        result = yield from room_loot(room)
        total += result
    yield total

rooms = iter([iter(["меч", "утка"]), iter([]), iter(["щит"])])
print(list(raid(rooms)))
# ["меч", "утка", "щит", "3"]
print(list(raid([]))) # ["0"]
print(list(room_loot(["утка"]))) # ["утка"]
