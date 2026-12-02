class LabDoor:
    def __init__(self, name, log):
        self.name = name
        self.log = log
        self.is_open = False

    def __enter__(self):
        if self.is_open:
            raise RuntimeError("Дверь уже открыта")
        self.is_open = True
        self.log.append(f"open:{self.name}")
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.is_open = False
        self.log.append(f"close:{self.name}")
        return False


log = []
door = LabDoor("A", log)

with door as opened_door:
    assert opened_door.is_open

assert not door.is_open
assert log == ["open:A", "close:A"]


log = []
door_a = LabDoor("A", log)
door_b = LabDoor("B", log)

try:
    with door_a:
        with door_b:
            raise ValueError("Ошибка внутри лаборатории")
except ValueError:
    pass

assert log == ["open:A", "open:B", "close:B", "close:A"]
assert not door_a.is_open
assert not door_b.is_open


log = []
door = LabDoor("A", log)

with door:
    pass

with door:
    pass

assert log == ["open:A", "close:A", "open:A", "close:A"]


log = []
door = LabDoor("A", log)

try:
    with door:
        with door:
            pass
except RuntimeError:
    pass

assert log == ["open:A", "close:A"]
assert not door.is_open

print("Все проверки пройдены")