class Dunon:
    def __init__(self, rooms):
        self._rooms = rooms
        self._pos =0
    def __iter__(self):
        return self
    def __next__(self):
        if self._pos >= len(self._rooms):
            raise StopIteration
        rooms = self._rooms[self._pos]
        self._pos += 1
        return rooms

class Dungeon:
    def __init__(self, rooms):
        self._rooms = tuple(rooms)

    def __iter__(self):
        return Dunon(self._rooms)

dungeon = Dungeon(["скелет", "сундук", "выход"])
a, b = iter(dungeon), iter(dungeon)
print(next(a)) # "скелет"
print(next(a)) # "сундук"
print(next(b)) # "скелет"
print(list(a)) # ["выход"]
print(list(b)) # ["сундук", "выход"]
