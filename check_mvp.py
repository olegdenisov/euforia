"""Полная локальная проверка текущего состава «Переправы» на macOS."""

import json
import os
import signal
import subprocess
import sys
import tempfile
import time
from contextlib import suppress
from pathlib import Path

STEP_SECONDS = 30
TOTAL_SECONDS = 60


def stop_group(pid: int) -> None:
    if pid <= 1:
        raise ValueError("Недопустимый номер группы")
    with suppress(ProcessLookupError):
        os.killpg(pid, signal.SIGKILL)


def step(deadline: float, *args: str) -> None:
    command = [sys.executable, "-B", "-X", "utf8", "-m", *args]
    print(*command, flush=True)
    if time.monotonic() >= deadline:
        raise SystemExit(124)
    # Отдельная группа на шаг. Вложенная проверка оставляет внешней
    # команде номер своей группы на случай обрыва самого pytest.
    parent = os.environ.get("MVP_GROUPS")
    with tempfile.TemporaryDirectory(dir=parent) as tmp:
        groups = Path(tmp)
        env = dict(os.environ, MVP_GROUPS=str(groups))
        with subprocess.Popen(
            command, stdin=subprocess.DEVNULL, start_new_session=True, env=env
        ) as process:
            marker = groups / f"{process.pid}.pgid"
            try:
                if parent:
                    marker.touch()
                limit = min(STEP_SECONDS, deadline - time.monotonic())
                code = process.wait(timeout=limit)
            except subprocess.TimeoutExpired:
                print("Превышено время проверки", file=sys.stderr)
                raise SystemExit(124) from None
            finally:
                # После выхода лидера в группе могут оставаться потомки.
                stop_group(process.pid)
                marker.unlink(missing_ok=True)
                for nested in groups.rglob("*.pgid"):
                    stop_group(int(nested.stem))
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
    step(deadline, "coverage", "json", "-o", str(report))
    files = json.loads(report.read_text())["files"]
    # Сложение проверяется в отдельном процессе. Одного импорта недостаточно.
    source = "euforia/quantities.py"
    lines = Path(source).read_text().splitlines()
    control, = (i for i, line in enumerate(lines, 1) if "self.value + other.value" in line)
    if control not in files[source]["executed_lines"]:
        print("Нет покрытия сложения из дочернего процесса", file=sys.stderr)
        return 7
    return 124 if time.monotonic() >= deadline else 0


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        sys.exit(check(Path(tmp)))
