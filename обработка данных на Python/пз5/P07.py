from pathlib import Path
import subprocess


def log_run(cmd: list[str], log_path: str, timeout: int = 2) -> int:
  result = subprocess.run(
      cmd, capture_output=True, text=True, timeout=timeout
  )

  log_content = result.stdout + result.stderr

  Path(log_path).write_text(log_content, encoding="utf-8")

  return result.returncode

import sys
from pathlib import Path

if __name__ == "__main__":
  log_file = "test_run.log"

  cmd = [sys.executable, "-c", "print('Audit success test')"]
  code = log_run(cmd, log_file, timeout=2)

  log_content = Path(log_file).read_text(encoding="utf-8")

  print(f"Код возврата процесса: {code}")
  print(f"Содержимое файла лога:\n{log_content}")

  assert code == 0, f"Ожидался код 0, но получен {code}"
  assert "Audit success test" in log_content, "В логе не найдено ожидаемое сообщение"

  Path(log_file).unlink(missing_ok=True)
  print("\nПроверка задачи 7 прошла успешно!")