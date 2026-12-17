"""Импорт ядра без окружения разработчика, терминала и старого дерева."""

import os
import subprocess
import sys
from pathlib import Path

PROBE = """
import builtins
import sys
from pathlib import Path

def forbidden(*args):
    raise AssertionError(args)

builtins.input = forbidden
sys.stdin = None
sys.path.insert(0, sys.argv[1])
before = set(sys.modules)
import euforia
from euforia.application import Draft, confirm
from euforia.identity import CampaignId, PlanKey, StartKey
from euforia.simulation import _prepare_food, _prepare_year, open_g1
from euforia.quantities import Coins, Measures, PricePerMeasure

assert Measures(4) * PricePerMeasure(3) == Coins(12)
state = open_g1(StartKey(CampaignId(7)))
view = state.summary()
plan = confirm(state, view.crown, Draft(PlanKey(view.opening), view.crown, "Бор", 5))
candidate = _prepare_food(state, view.crown, plan)
assert candidate.accepted.time.cursor == 1
assert candidate.aid.stocks.ration == Measures(1)
assert candidate.stocks.ration == Measures(0)
assert candidate.information.fact.deficit == Measures(3)
result = _prepare_year(state, view.crown, plan).state
assert (result.time.year, result.time.closed_years, result.time.cursor) == (2, 1, 1)
assert result.summary().affordable == Measures(3)
assert state.time.cursor == 0
assert Path(euforia.__file__).resolve().parent == Path(sys.argv[1]) / 'euforia'
for name in set(sys.modules) - before:
    top = name.partition('.')[0]
    assert top == 'euforia' or top in sys.stdlib_module_names, name
    assert top not in {'sqlite3', 'socket', 'tkinter'}, name
"""


def test_clean_import(tmp_path: Path) -> None:
    root = Path(__file__).resolve().parents[1]
    result = subprocess.run(
        [sys.executable, "-I", "-B", "-S", "-X", "utf8", "-c", PROBE, str(root)],
        cwd=tmp_path,
        env={**os.environ, "HOME": str(tmp_path), "XDG_DATA_HOME": str(tmp_path)},
        stdin=subprocess.DEVNULL,
        capture_output=True,
        timeout=5,
        check=True,
    )
    assert result.stdout == result.stderr == b""
    assert not list(tmp_path.iterdir())


def test_child_sum() -> None:
    subprocess.run(
        [
            sys.executable, "-B", "-X", "utf8", "-c",
            "import os\n"
            "if os.environ.get('MVP_RESULT'):\n"
            "    from coverage import Coverage\n"
            "    Coverage.current().switch_context('child-sum')\n"
            "from euforia.quantities import Coins, Measures\n"
            "for unit in (Coins, Measures):\n"
            "    assert unit(1) + unit(1) == unit(2)\n"
            "    assert unit(2**100) + unit(1) == unit(2**100 + 1)",
        ],
        stdin=subprocess.DEVNULL,
        timeout=5,
        check=True,
    )
