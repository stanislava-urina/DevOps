import os
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import contextmanager


@contextmanager
def draft_report(path):
    path = Path(path)

    with TemporaryDirectory(dir=path.parent) as temp_dir:
        temp_path = Path(temp_dir) / "draft.txt"

        with open(temp_path, "w", encoding="utf-8") as file:
            yield file

        os.replace(temp_path, path)


report_path = Path("report.txt")

with open(report_path, "w", encoding="utf-8") as file:
    file.write("Старая версия\n")


with draft_report(report_path) as file:
    file.write("Все драконы посчитаны.\n")

with open(report_path, encoding="utf-8") as file:
    assert file.read() == "Все драконы посчитаны.\n"


try:
    with draft_report(report_path) as file:
        draft_path = Path(file.name)
        temp_dir = draft_path.parent
        file.write("Только начало...")
        raise ValueError("писарь ушёл на обед")
except ValueError:
    pass

assert not file.closed
assert not temp_dir.exists()

with open(report_path, encoding="utf-8") as file:
    assert file.read() == "Все драконы посчитаны.\n"


with draft_report(report_path) as file:
    pass

with open(report_path, encoding="utf-8") as file:
    assert file.read() == ""


report_path.unlink()

try:
    with draft_report(report_path) as file:
        raise ValueError("Ошибка")
except ValueError:
    pass

assert not report_path.exists()

print("Все проверки пройдены")