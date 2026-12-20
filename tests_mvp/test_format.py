"""Независимые числа, хеши PF-07 и различающие контрпримеры G1."""

import json
import shutil
import sys
from dataclasses import replace
from fractions import Fraction
from hashlib import sha256
from pathlib import Path
from typing import Any

import pytest

from euforia import p7
from euforia.canonical import (
    BLOB_LIMIT,
    counter,
    decimal,
    encode,
    integer,
    pair,
    parse,
    rational,
)
from euforia.codec import decode_g1, encode_g1
from euforia.future import choice
from euforia.history import prepare
from euforia.identity import CampaignId, StartKey
from euforia.layout import read
from euforia.p7 import Access, assess
from euforia.quantities import Coins, Measures
from euforia.simulation import State, _YearCandidate, open_g1

ALL = Access(True, False, True, True, True, True)


def game(limit: int, c: int = 7) -> tuple[State, _YearCandidate]:
    a = open_g1(StartKey(CampaignId(c)))
    plan = choice(a, limit)
    assert plan is not None
    return a, prepare(a, plan)


def test_bytes() -> None:
    raw = b'["0","-1","9007199254740993","9223372036854775808","9223372036854775809",["1","3"],["-1","3"],["0","1"]]'
    assert (
        encode(
            [decimal(i) for i in (0, -1, 2**53 + 1, 2**63, 2**63 + 1)]
            + [pair(Fraction(i, 3)) for i in (1, -1, 0)]
        )
        == raw
    )
    assert rational(["1", "3"]) == Fraction(1, 3)
    assert (
        encode({"b": "\n\t\x08", "a": "Бор"})
        == r'{"a":"Бор","b":"\u000a\u0009\u0008"}'.encode()
    )
    for bad in (
        b'{"a":true,"a":false}',
        b'{"b":[],"a":[]}',
        b"null",
        b"12",
        b"1.0",
        b"NaN",
        b'"\\ud800"',
        b'"\\n"',
        b"[] ",
        b"\xff",
        b"\xef\xbb\xbf[]",
        b"",
    ):
        with pytest.raises(ValueError):
            parse(bad)
    for number in (True, 1, None, "-0", "00", "+1", "١", "1.0", "1e2", "1\n"):
        with pytest.raises(ValueError):
            integer(number)


@pytest.mark.parametrize(
    "ratio",
    [
        ["0", "2"],
        ["2", "4"],
        ["1", "0"],
        ["1", "-2"],
        ["1"],
        ["1", "9" * 1025],
    ],
    ids=["zero", "gcd", "division", "sign", "length", "digits"],
)
def test_invalid_ratio(ratio: list[str]) -> None:
    with pytest.raises(ValueError):
        rational(ratio)


@pytest.mark.parametrize(
    "a,b", [(2, 4), (0, 3), (1, -3), (1, 0), (True, 3), (1, True)],
    ids=["gcd", "zero", "sign", "division", "bool-a", "bool-b"],
)
def test_invalid_fraction(a: int, b: int) -> None:
    class Source:
        def as_integer_ratio(self) -> tuple[int, int]:
            return a, b

    # Конструктор доверяет обещанию источника о нормализации.
    value = Fraction(Source())
    with pytest.raises(ValueError):
        pair(value)


def test_limits() -> None:
    for size in (1, 1023, 1024):
        for sign in (-1, 1):
            n = (10**size - 1) * sign
            assert integer(decimal(n)) == n
            for number in (Fraction(1, abs(n)), Fraction(n, 1)):
                assert rational(pair(number)) == number
    for n in (-(10**1024), 10**1024):
        for value in (Fraction(n, 1), Fraction(1, abs(n))):
            with pytest.raises(ValueError):
                pair(value)
        with pytest.raises(ValueError):
            integer(str(n))
        with pytest.raises(ValueError):
            decimal(n)
    assert counter(2**63 - 1) == 2**63 - 1 and counter(0) == 0
    for n in (-1, 2**63, True):
        with pytest.raises(ValueError):
            counter(n)
    with pytest.raises(ValueError):
        counter(0, year=True)
    for good, bad in [
        ("a" * (BLOB_LIMIT - 2), "a" * (BLOB_LIMIT - 1)),
        ([""] * 100000, [""] * 100001),
    ]:
        assert parse(encode(good)) == good
        with pytest.raises(ValueError):
            encode(bad)
        with pytest.raises(ValueError):
            parse(json.dumps(bad, separators=(",", ":")).encode())
    assert parse(b"[" * 32 + b"]" * 32) is not None
    for n in (33, 5000):
        with pytest.raises(ValueError):
            parse(b"[" * n + b"]" * n)


def test_boundaries() -> None:
    for limit in range(13):
        a, b = game(limit)
        raw = encode_g1(a, b)
        assert decode_g1(raw) == (a, b)
        assert b.state.finance.released == Coins(limit % 3)
        if limit == 5:
            assert (
                sha256(raw).hexdigest()
                == "ecaaf0223408436174ac9fd5d18b800c111ca7ae036f20c37f4dd7b3700befc3"
            )
            assert (
                json.loads(raw)["branch"][4]
                == "a5b1023509281e6f9b124e79e8d9de926f1d6307691539d6159ed960dbb4e773"
            )
        assert (
            sha256(encode_g1(a)).hexdigest()
            == "625aa9ef88a29eb499d92be022b3487f5b96babb15bbcabbfe3a3b88fd859dbe"
        )
    with pytest.raises(ValueError):
        encode_g1(*game(5, 2**63))


def test_before_projection() -> None:
    a, b = game(5)
    s = b.state
    wrong: Any = Coins(4)
    for changed in (
        replace(s, campaign=replace(s.campaign, food_need=Measures(3))),
        replace(s, population=replace(s.population, need=wrong)),
        replace(s, time=replace(s.time, closed_years=True)),
        replace(s, finance=replace(s.finance, released=Measures(2))),  # type: ignore[arg-type]
    ):
        with pytest.raises(ValueError):
            encode_g1(a, replace(b, state=changed))
    with pytest.raises(ValueError, match="Отчёт"):
        encode_g1(
            replace(a, information=replace(a.information, report=s.information.report))
        )


def _bytes(x: object) -> bytes:
    return json.dumps(
        x, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode()


def _hash(x: object) -> str:
    return sha256(_bytes(x)).hexdigest()


def test_receipt_and_report(tmp_path: Path) -> None:
    directory = tmp_path.resolve()
    for name in p7._FILES:
        if name != "definitions":
            shutil.copyfile(Path(p7.__file__).parent / name, directory / name)
    good = encode_g1(*game(5))
    assert assess(good, ALL, directory=directory).mask == "100000"
    for stale in (False, True):
        doc = json.loads(good)
        item = doc["history"][1]
        h = item["header"]
        if stale:
            request = item["parts"]["input"][0][1]
            h[11][7] = _hash([*request[:-1], "4"])
        else:
            facts = item["parts"]["facts"]
            facts[-2][7] = "4"
            (row,) = (r for r in h[10] if r[0] == "facts")
            row[4] = _hash(["facts", "1", facts])
        doc["branch"][4] = item["hash"] = _hash(h)
        bad = _bytes(doc)
        assert assess(bad, ALL, directory=directory).mask == (
            "000000" if stale else "100000"
        )
        assert assess(bad, ALL).mask == "000000"
        if stale:
            with pytest.raises(ValueError, match="Receipt"):
                read(bad)
        else:
            with pytest.raises(ValueError, match="Отчёт"):
                decode_g1(bad)


def test_supply(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    directory = tmp_path.resolve()
    for name in p7._FILES:
        shutil.copyfile(Path(p7.__file__).parent / name, directory / name)
    for name in ("history", "g1"):
        (directory / name).mkdir()
        (directory / name / "__init__.py").write_text("raise AssertionError()")
    raw = encode_g1(*game(5))

    def probe() -> str:
        return assess(raw, ALL, directory=directory).mask

    assert probe() == "111110"
    for name, want in (
        ("future.py", "110110"),
        ("history.py", "110010"),
        ("g1.py", "100000"),
        ("layout.py", "000000"),
    ):
        (directory / name).write_text("raise AssertionError()")
        assert probe() == want
    monkeypatch.setitem(sys.modules, "_euforia_g1_verified.history", sys)
    assert assess(raw, ALL).mask == "000000"


def test_modes() -> None:
    raw = encode_g1(*game(5))
    for access, mask in (
        (Access(), "110000"),
        (replace(ALL, external=True), "110000"),
        (replace(ALL, live=False), "110000"),
        (replace(ALL, head=False), "110110"),
        (replace(ALL, future=False), "110110"),
        (replace(ALL, path=False), "111010"),
        (replace(ALL, export=False), "111100"),
        (replace(ALL, head=False, path=False), "110010"),
    ):
        assert assess(raw, access).mask == mask
    selected = assess(raw, ALL)
    assert selected.restored and selected.prepare and selected.choice
    a, b = selected.restored
    assert selected.prepare(a, selected.choice(a, 5)) == b
    assert selected.choice(b.state, 9).limit.value == 9
    assert assess(raw.replace(b'"rules"', b'"other"'), ALL).mask == "000000"
