"""PF05-N01. Вложенная запись должна быть остановлена вместе с шагом."""

import os
import time
from pathlib import Path

import pytest

import check_mvp

CHILD = """
import os
import time
from pathlib import Path

Path("pid.tmp").write_text(str(os.getpid()))
Path("pid.tmp").replace("pid")
time.sleep(3)
Path("late").touch()
"""
PARENT = """
import os
import subprocess
import sys
import time
from pathlib import Path

child = subprocess.Popen([sys.executable, "-B", "-c", {child!r}])
assert os.getpgid(child.pid) == os.getpgrp()
while not Path("pid").exists():
    time.sleep(0.01)
if sys.argv[1] == "error":
    sys.exit(9)
time.sleep(10)
"""


@pytest.mark.parametrize("reason", ["error", "step", "total", "nested"])
def test_no_late_write(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, reason: str
) -> None:
    monkeypatch.chdir(tmp_path)
    (tmp_path / "probe.py").write_text(PARENT.format(child=CHILD))
    if reason == "step":
        monkeypatch.setattr(check_mvp, "STEP_SECONDS", 0.8)
    module = "probe"
    if reason == "nested":
        module = "outer"
        monkeypatch.setenv("PYTHONPATH", str(Path(check_mvp.__file__).parent))
        (tmp_path / "outer.py").write_text(
            'import time, check_mvp\n'
            'check_mvp.step(time.monotonic() + 8, "probe", "nested")\n'
        )
    deadline = time.monotonic() + (0.8 if reason in ("total", "nested") else 5)
    with pytest.raises(SystemExit) as failure:
        check_mvp.step(deadline, module, reason)
    assert failure.value.code == (9 if reason == "error" else 124)
    pid = int((tmp_path / "pid").read_text())
    assert_gone(pid)
    time.sleep(3.1)
    with pytest.raises(ProcessLookupError):
        os.kill(pid, 0)
    assert not (tmp_path / "late").exists()


# Оборвать сам вызов mkdir с нужной стороны, без возврата в finally шага.
LAUNCHER = """
import os
import signal
import sys
import time
from pathlib import Path

import check_mvp

mode = sys.argv[1]
mkdir = Path.mkdir

def interrupt(group, *args, **kwargs):
    if group.parent != Path(os.environ["MVP_GROUPS"]):
        return mkdir(group, *args, **kwargs)
    if mode == "after":
        mkdir(group, *args, **kwargs)
    Path("waiting").write_text(group.name)
    if mode == "deep":
        signal.pause()
    os._exit(9)

Path("launcher").write_text(str(os.getpid()))
if mode != "running":
    Path.mkdir = interrupt
check_mvp.step(time.monotonic() + 8, "leaf")
"""
OUTER = """
import subprocess
import sys
import time
from pathlib import Path

import check_mvp

if sys.argv[1] == "deep":
    check_mvp.step(time.monotonic() + 8, "launcher", "deep")
else:
    subprocess.Popen([sys.executable, "-B", "-m", "launcher", "running"])
    while not Path("pid").exists():
        time.sleep(0.01)
    sys.exit(9)
"""


def assert_gone(pid: int) -> None:
    # После SIGKILL дать ОС убрать запись об осиротевшем процессе.
    deadline = time.monotonic() + 1
    while True:
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return
        if time.monotonic() >= deadline:
            pytest.fail(f"Остался процесс {pid}")
        time.sleep(0.01)


@pytest.mark.parametrize("mode", ["before", "after", "deep", "running"])
def test_interrupted_launch(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch, mode: str
) -> None:
    monkeypatch.chdir(tmp_path)
    monkeypatch.setenv("PYTHONPATH", str(Path(check_mvp.__file__).parent))
    Path("leaf.py").write_text(CHILD)
    Path("launcher.py").write_text(LAUNCHER)
    Path("outer.py").write_text(OUTER)
    module = "outer" if mode in ("deep", "running") else "launcher"
    with pytest.raises(SystemExit) as failure:
        check_mvp.step(time.monotonic() + (0.8 if mode == "deep" else 5), module, mode)
    assert failure.value.code == (124 if mode == "deep" else 9)
    assert_gone(int(Path("launcher").read_text()))
    if mode == "running":
        assert_gone(int(Path("pid").read_text()))
        time.sleep(3.1)
    else:
        assert_gone(int(Path("waiting").read_text()))
        assert not Path("pid").exists()
    assert not Path("late").exists()
