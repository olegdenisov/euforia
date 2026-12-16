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

Path("pid").write_text(str(os.getpid()))
time.sleep(3)
Path("late").touch()
"""
PARENT = """
import subprocess
import sys
import time
from pathlib import Path

child = subprocess.Popen([sys.executable, "-B", "-c", {child!r}])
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
    time.sleep(3.1)
    with pytest.raises(ProcessLookupError):
        os.kill(pid, 0)
    assert not (tmp_path / "late").exists()
