import io
from pathlib import Path
from contextlib import contextmanager, nullcontext


@contextmanager
def event_log(target):
    if isinstance(target, (str, Path)):
        with open(target, "a", encoding="utf-8") as file:
            yield file
    else:
        with nullcontext(target) as file:
            yield file


def write_event(target, message):
    with event_log(target) as file:
        file.write(message + "\n")


write_event("events.txt", "Старт")
write_event("events.txt", "Финиш")

with open("events.txt", encoding="utf-8") as file:
    assert file.read() == "Старт\nФиниш\n"


buffer = io.StringIO()

write_event(buffer, "Кот вошёл в чат")

assert not buffer.closed
assert buffer.getvalue() == "Кот вошёл в чат\n"


buffer = io.StringIO("Привет")
buffer.seek(3)

write_event(buffer, "Кот")

assert not buffer.closed
assert buffer.getvalue() == "ПриветКот\n"


try:
    with event_log("events.txt") as file:
        assert not file.closed
        raise ValueError("Ошибка записи")
except ValueError:
    assert file.closed


buffer = io.StringIO()

try:
    with event_log(buffer) as stream:
        assert stream is buffer
        raise ValueError("Ошибка записи")
except ValueError:
    assert not buffer.closed

print("Все проверки пройдены")