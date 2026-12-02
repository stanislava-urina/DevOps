import subprocess
import sys


FAST = "print(42)"
BROKEN = "raise SystemExit(7)"
SLEEPY = "import time; time.sleep(30)"


def run_robot(code, timeout):
    command = [sys.executable, "-c", code]

    with subprocess.Popen(
        command,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8"
    ) as proc:
        try:
            stdout, stderr = proc.communicate(timeout=timeout)
        except subprocess.TimeoutExpired as error:
            proc.kill()
            proc.communicate()
            raise error

        if proc.returncode != 0:
            raise subprocess.CalledProcessError(
                proc.returncode,
                command,
                output=stdout,
                stderr=stderr
            )

        return stdout


assert run_robot(FAST, timeout=3) == "42\n"


try:
    run_robot(BROKEN, timeout=3)
except subprocess.CalledProcessError as error:
    assert error.returncode == 7
    assert error.output == ""
    assert error.stderr == ""


try:
    run_robot(SLEEPY, timeout=0.2)
except subprocess.TimeoutExpired:
    pass


assert run_robot("pass", timeout=3) == ""


assert run_robot(
    "import sys; print('Ошибка', file=sys.stderr)",
    timeout=3
) == ""


assert run_robot(
    'print("x" * 100000)',
    timeout=3
).startswith("x" * 100)

print("Все проверки пройдены")