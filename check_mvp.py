"""Полная локальная проверка текущего состава «Переправы» на macOS."""

import errno
import json
import os
import signal
import subprocess
import sys
import tempfile
import time
from contextlib import nullcontext, suppress
from pathlib import Path

STEP_SECONDS = 30
TOTAL_SECONDS = 60

# До разрешения не загружаем site, окружение Python или проверяемый модуль.
# При гибели родителя единственный писатель исчезает, чтение возвращает EOF.
_WAIT = """
import os, sys
if os.read(0, 1) != b"+":
    sys.exit(1)
os.environ["MVP_GROUPS"] = os.path.join(os.environ["MVP_GROUPS"], str(os.getpid()))
os.execv(sys.argv[1], sys.argv[1:])
"""


def stop_group(pid: int) -> None:
    if pid <= 1:
        raise ValueError("Недопустимый номер группы")
    with suppress(ProcessLookupError):
        os.killpg(pid, signal.SIGKILL)


def stop_tree(group: Path) -> None:
    # Только процессы этой группы могут регистрировать её прямых детей.
    # Сначала останавливаем их, затем обходим детей до удаления каталога.
    stop_group(int(group.name))
    while True:
        try:
            group.rmdir()
            return
        except OSError as error:
            if error.errno != errno.ENOTEMPTY:
                raise
        for child in group.iterdir():
            # Вложенный шаг мог завершить удаление во время обхода.
            with suppress(FileNotFoundError):
                stop_tree(child)


def step(deadline: float, *args: str) -> None:
    command = [sys.executable, "-B", "-X", "utf8", "-m", *args]
    print(*command, flush=True)
    if time.monotonic() >= deadline:
        raise SystemExit(124)
    parent = os.environ.get("MVP_GROUPS")
    with nullcontext(parent) if parent else tempfile.TemporaryDirectory() as root:
        with subprocess.Popen(
            [sys.executable, "-I", "-S", "-c", _WAIT, *command],
            stdin=subprocess.PIPE, start_new_session=True,
            env=dict(os.environ, MVP_GROUPS=root),
        ) as process:
            group = Path(root) / str(process.pid)
            group.mkdir()
            try:
                limit = min(STEP_SECONDS, deadline - time.monotonic())
                if limit <= 0:
                    raise subprocess.TimeoutExpired(command, limit)
                # Закрытый после передачи байта канал даёт шагу пустой stdin.
                process.communicate(b"+", timeout=limit)
                code = process.returncode
            except subprocess.TimeoutExpired:
                print("Превышено время проверки", file=sys.stderr)
                raise SystemExit(124) from None
            finally:
                stop_tree(group)
    print("Код выхода", code, flush=True)
    if code:
        raise SystemExit(code if code > 0 else 128 - code)


def check(directory: Path) -> int:
    deadline = time.monotonic() + TOTAL_SECONDS
    for name in (
        "PYTHONPATH", "PYTHONOPTIMIZE", "PYTEST_ADDOPTS", "PYTEST_PLUGINS",
        "COVERAGE_PROCESS_START",
    ):
        os.environ.pop(name, None)
    os.environ.update(
        PYTEST_DISABLE_PLUGIN_AUTOLOAD="1",
        COVERAGE_FILE=str(directory / ".coverage"),
        COVERAGE_RCFILE=str(Path("pyproject.toml").resolve()),
        MVP_RESULT=str(directory / "passed"),
    )
    paths = ("euforia", "tests_mvp", "check_mvp.py")
    step(deadline, "ruff", "check", *paths)
    step(deadline, "mypy", *paths)
    step(deadline, "coverage", "run", "-m", "pytest", "-x", "-v", "tests_mvp")
    if not (directory / "passed").is_file():
        print("Нет подтверждения всех обязательных проверок", file=sys.stderr)
        return 6
    step(deadline, "coverage", "combine")
    step(deadline, "coverage", "report", "-m")
    report = directory / "coverage.json"
    step(deadline, "coverage", "json", "--show-contexts", "-o", str(report))
    files = json.loads(report.read_text())["files"]
    # WP01-R04. Обычные платежи тоже покрывают сложение. Нужен след именно пробы.
    source = "euforia/quantities.py"
    lines = Path(source).read_text().splitlines()
    control, = (i for i, line in enumerate(lines, 1) if "self.value + other.value" in line)
    if "child-sum" not in files[source]["contexts"].get(str(control), []):
        print("Нет покрытия сложения из дочернего процесса", file=sys.stderr)
        return 7
    return 124 if time.monotonic() >= deadline else 0


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        sys.exit(check(Path(tmp)))
