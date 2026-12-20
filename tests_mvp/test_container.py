"""Реальные временные файлы G1. Строки фикстуры не являются путём P1 или P4."""

import ctypes
import fcntl
import json
import os
import shutil
import sqlite3
import subprocess
import sys
from hashlib import sha256
from pathlib import Path
from typing import Any

import pytest

from euforia import container, local, schema, sqlite_profile
from euforia.codec import encode_g1
from euforia.future import choice
from euforia.history import prepare
from euforia.identity import CampaignId, StartKey
from euforia.simulation import open_g1


def fixture_bytes(limit: int = 5) -> tuple[bytes, bytes]:
    a = open_g1(StartKey(CampaignId(7)))
    plan = choice(a, limit)
    assert plan is not None
    return encode_g1(a), encode_g1(a, prepare(a, plan))


def request(raw: bytes) -> str:
    return str(json.loads(raw)["history"][0]["header"][11][7])


def seed(root: Path, raw: bytes) -> Path:
    with container.locked(root, 7, request(raw), new=True) as store:
        assert store._transaction(raw, creating=True).candidate == raw
        assert store.inspect() == raw
        denied(store)
        # Независимое начальное условие только для временной V0. В продукте
        # ни возврат COMMIT, ни наличие правильной V не снимают неопределённость.
        owner = store._owner
        local._stamp(owner._fd, owner.binding + b"+" + sha256(raw).digest())
        return owner.path


def denied(store: container.Container) -> None:
    with pytest.raises(PermissionError):
        store.before_calculation()
    with pytest.raises(PermissionError):
        store.before_publication()
    with pytest.raises(PermissionError):
        store._transaction(b"")


def test_gate(tmp_path: Path) -> None:
    root = tmp_path.resolve()
    a, b = fixture_bytes()
    path = seed(root, a)
    with container.locked(root, 7, request(a)) as store:
        denied(store)
        assert store.inspect() == a
        store.before_calculation()
        store.before_publication()
        assert store._transaction(b).candidate == b
        assert store.inspect() == b
        denied(store)
    with container.locked(root, 7, request(a)) as reopened:
        assert reopened.inspect() == b
        denied(reopened)
    copy = root / "copy"
    shutil.copyfile(path, copy)
    assert container.view_copy(copy, 7).mask == "110000"
    assert copy.read_bytes() == path.read_bytes()


def test_constraints(tmp_path: Path) -> None:
    a, _ = fixture_bytes()
    p = seed(tmp_path.resolve(), a)
    with sqlite_profile.connection(p) as (db, fd):
        db.execute("BEGIN IMMEDIATE")
        schema.check(db)
        assert db.execute("PRAGMA foreign_keys").fetchone() == (1,)
        with pytest.raises(sqlite3.IntegrityError) as err:
            db.execute("INSERT INTO Pin VALUES (7,0,0,1)")
        assert err.value.sqlite_errorcode == sqlite3.SQLITE_CONSTRAINT_FOREIGNKEY
        for sql in (
            "UPDATE Boundary SET year='1'",
            "UPDATE Boundary SET year=1.0",
            "UPDATE Boundary SET previous=0",
            "UPDATE Section SET size=1",
            "UPDATE Receipt SET status='failed'",
            "DELETE FROM Boundary",
            "INSERT INTO Section SELECT * FROM Section",
        ):
            with pytest.raises(sqlite3.IntegrityError):
                db.execute(sql)
        db.execute("ROLLBACK")
        assert db.execute("SELECT COUNT(*) FROM Pin").fetchone() == (0,)
        for key, bad in (
            ("journal_mode", "memory"),
            ("synchronous", "2"),
            ("fullfsync", "0"),
            ("foreign_keys", "0"),
            ("busy_timeout", "0"),
            ("read_uncommitted", "1"),
            ("trusted_schema", "1"),
        ):
            db.execute(f"PRAGMA {key}={bad}")
            with pytest.raises(ValueError):
                sqlite_profile.verify(db, p, fd)
            value: Any = dict(sqlite_profile.SETTINGS, journal_mode="delete")[key]
            db.execute(f"PRAGMA {key}={value}")
            sqlite_profile.verify(db, p, fd)


def test_wrong_file(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = tmp_path.resolve()
    a, b = fixture_bytes()
    path = seed(root, a)
    wrong = path.with_name("7-1")
    shutil.copyfile(path, wrong)
    before = path.read_bytes()
    with container.locked(root, 7, request(a)) as store:
        assert store.inspect() == a
        monkeypatch.setattr(
            container, "connection", lambda _: sqlite_profile.connection(wrong)
        )
        with pytest.raises(ValueError, match="другая БД"):
            store._transaction(b)
    assert path.read_bytes() == wrong.read_bytes() == before


_HOLD = """
import fcntl,sys
with open(sys.argv[1],"r+b") as f:
    try: fcntl.flock(f,fcntl.LOCK_EX|fcntl.LOCK_NB)
    except BlockingIOError: sys.exit(23)
    print("locked",flush=True)
    sys.stdin.buffer.read(1)
"""


def test_lock_loss(tmp_path: Path) -> None:
    root = tmp_path.resolve()
    a, b = fixture_bytes()
    path = seed(root, a)
    before = path.read_bytes()
    cmd = [sys.executable, "-I", "-B", "-c", _HOLD, str(path.parent / "P1")]

    def compete() -> int:
        return subprocess.run(cmd, stdin=subprocess.DEVNULL, timeout=5).returncode

    with container.locked(root, 7, request(a)) as store:
        assert compete() == 23
        assert store.inspect() == a
        assert compete() == 23
        fcntl.flock(store._owner._fd, fcntl.LOCK_UN)
        with subprocess.Popen(
            cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE
        ) as other:
            try:
                assert other.stdout and other.stdout.readline() == b"locked\n"
                with pytest.raises(ValueError, match="Разрыв"):
                    store._transaction(b)
            finally:
                other.communicate(b"+", timeout=5)
        assert other.returncode == 0
        with pytest.raises(ValueError):
            store.inspect()
    assert compete() == 0 and path.read_bytes() == before


def test_replacement(tmp_path: Path) -> None:
    root = tmp_path.resolve()
    a, b = fixture_bytes()
    path = seed(root, a)
    old = path.read_bytes()
    with container.locked(root, 7, request(a)) as store:
        store.inspect()
        path.rename(root / "original")
        shutil.copyfile(root / "original", path)
        with pytest.raises(ValueError):
            store._transaction(b)
    with pytest.raises(ValueError), container.locked(root, 7, request(a)):
        pytest.fail("Копия получила владение")
    assert path.read_bytes() == old and container.view_copy(path, 7).mask == "110000"


def test_modes_and_damage(tmp_path: Path) -> None:
    root = tmp_path.resolve()
    a, _ = fixture_bytes()
    path = seed(root, a)
    for sql in (
        "CREATE VIEW extra AS SELECT 1",
        "DELETE FROM Segment WHERE code='delivery'",
        "UPDATE Section SET checksum=lower(hex(zeroblob(32)))",
        "PRAGMA user_version=2",
        "PRAGMA journal_mode=WAL",
    ):
        copy = root / "damaged"
        shutil.copyfile(path, copy)
        db = sqlite3.connect(copy, autocommit=True)
        db.execute(sql).fetchall()
        db.close()
        old = copy.read_bytes()
        with pytest.raises((ValueError, sqlite3.Error)):
            container.view_copy(copy, 7)
        assert copy.read_bytes() == old
        copy.unlink()
    with (path.parent / "P1").open("ab") as lock:
        lock.write(b"+")
    with pytest.raises(ValueError), container.locked(root, 7, request(a)):
        pytest.fail("Старое поколение")
    assert container.view_copy(path, 7).mask == "110000"


def test_external_bounds(tmp_path: Path) -> None:
    path = tmp_path.resolve() / "large"
    with path.open("wb") as file:
        for size in (2**28 - 1, 2**28):
            file.truncate(size)
            assert local.regular(path).st_size == size
        file.truncate(2**28 + 1)
        with pytest.raises(ValueError, match="Размер"):
            container.view_copy(path, 7)


def test_no_reentry(tmp_path: Path) -> None:
    root = tmp_path.resolve()
    a, _ = fixture_bytes()
    with container.locked(root, 7, request(a), new=True) as store:
        denied(store)
    with container.locked(root, 7, request(a)) as store:
        with pytest.raises(ValueError, match="повторить"):
            store._transaction(a, creating=True)
    with (
        pytest.raises(FileExistsError),
        container.locked(root, 7, request(a), new=True),
    ):
        pytest.fail("Замена файла")


def test_lost_lock_without_competitor(tmp_path: Path) -> None:
    root = tmp_path.resolve()
    a, _ = fixture_bytes()
    seed(root, a)
    with container.locked(root, 7, request(a)) as store:
        assert store.inspect() == a
        fcntl.flock(store._owner._fd, fcntl.LOCK_UN)
        with pytest.raises(ValueError, match="Разрыв"):
            store.before_publication()
        with pytest.raises(ValueError, match="прекращено"):
            store.before_calculation()


def test_refuse_mutation(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    a, b = fixture_bytes()
    insert = schema.insert
    for i, sql in enumerate(
        (
            "UPDATE Section SET size=size",
            "DELETE FROM Receipt",
            "COMMIT",
            "INSERT INTO Section SELECT * FROM Section WHERE true ON CONFLICT DO UPDATE SET size=size",
            "INSERT OR REPLACE INTO Receipt SELECT * FROM Receipt",
        )
    ):
        root = tmp_path.resolve() / str(i)
        root.mkdir()
        path = seed(root, a)
        before = path.read_bytes()

        # Дефект самого адаптера под штатным авторизатором. Даже подмена
        # идентичными строками оставит лишние физические изменения.
        def invalid(
            db: sqlite3.Connection, doc: dict[str, Any], *, creating: bool
        ) -> None:
            db.execute(sql)
            insert(db, doc, creating=creating)

        with monkeypatch.context() as m, container.locked(root, 7, request(a)) as store:
            m.setattr(schema, "insert", invalid)
            assert store.inspect() == a
            if i < 4:
                with pytest.raises(sqlite3.DatabaseError) as fault:
                    store._transaction(b)
                assert fault.value.sqlite_errorcode == sqlite3.SQLITE_AUTH
            else:
                with pytest.raises(ValueError, match="Лишнее изменение"):
                    store._transaction(b)
            denied(store)
        assert before == path.read_bytes()
        with container.locked(root, 7, request(a)) as reopened:
            assert reopened.inspect() == a
            denied(reopened)


def test_recovery_failure(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    a, b = fixture_bytes()
    root = tmp_path.resolve()
    path = seed(root, a)
    with container.locked(root, 7, request(a)) as store:
        store.inspect()
        with monkeypatch.context() as m:

            def failed(owner: local.Owner) -> None:
                raise OSError("Барьер после закрытия")

            m.setattr(local.Owner, "barriers", failed)
            with pytest.raises(OSError):
                store._transaction(b)
            denied(store)
    assert container.view_copy(path, 7).mask == "110000"
    with container.locked(root, 7, request(a)) as store:
        assert store.inspect() == b
        denied(store)


def test_build_and_binding(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    a, _ = fixture_bytes()
    root = tmp_path.resolve()
    path = seed(root, a)
    with pytest.raises(ValueError), container.locked(root, 7, "f" * 64):
        pytest.fail("Подмена запроса")
    with monkeypatch.context() as m:
        m.setattr(sqlite_profile, "_SOURCE", "foreign")
        with pytest.raises(ValueError, match="Сборка"):
            container.view_copy(path, 7)
    link = root / "alias"
    link.symlink_to(path)
    with pytest.raises(ValueError):
        container.view_copy(link, 7)
    other = root / "other"
    shutil.copytree(path.parent, other / "7")
    with pytest.raises((ValueError, OSError)), container.locked(other, 7, request(a)):
        pytest.fail("Копия P1 и БД получила полномочия")
    with container.locked(root, 7, request(a)) as store:
        store.inspect()
        store.before_calculation()
    with container.locked(root, 7, request(a)) as current:
        with pytest.raises(ValueError):
            store.before_calculation()
        assert current.inspect() == a


def test_only_next_version(tmp_path: Path) -> None:
    root = tmp_path.resolve()
    a, b = fixture_bytes()
    _, other = fixture_bytes(6)
    assert (
        sha256(b).hexdigest()
        == "ecaaf0223408436174ac9fd5d18b800c111ca7ae036f20c37f4dd7b3700befc3"
    )
    assert (
        sha256(other).hexdigest()
        == "3ccbff81bab8cb4ba73b1dde951303c9e37b5b0c4db4a50c6fc8ab62ab953cdc"
    )
    with container.locked(root, 7, request(a), new=True) as new:
        with pytest.raises(ValueError, match="одной V0"):
            new._transaction(b, creating=True)
        assert not new._owner.path.read_bytes()

    base = root / "existing"
    base.mkdir()
    path = seed(base, a)
    with container.locked(base, 7, request(a)) as store:
        assert store.inspect() == a
        with pytest.raises(ValueError, match="добавление V1"):
            store._transaction(a)
        assert store.inspect() == a
        assert store._transaction(b).candidate == b
        # Только исходное условие контрпримера Review B с занятой V1.
        owner = store._owner
        local._stamp(owner._fd, owner.binding + b"+" + sha256(b).digest())
    before = path.read_bytes()
    with container.locked(base, 7, request(a)) as store:
        for attempt in (other, b, a):
            assert store.inspect() == b
            with pytest.raises(ValueError, match="добавление V1"):
                store._transaction(attempt)
            denied(store)
    assert path.read_bytes() == before
    with container.locked(base, 7, request(a)) as reopened:
        assert reopened.inspect() == b


def test_unlock_during_append(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = tmp_path.resolve()
    a, b = fixture_bytes()
    path = seed(root, a)
    before = path.read_bytes()
    wait = "import sys\nsys.stdin.buffer.read(1)\n"
    cmd = [sys.executable, "-I", "-B", "-c", wait + _HOLD, str(path.parent / "P1")]
    insert = schema.insert
    flock = fcntl.flock
    with container.locked(root, 7, request(a)) as store:
        assert store.inspect() == a
        fd = store._owner._fd
        lost = False
        # Освобождение строго после конфликта на втором открытии.
        with subprocess.Popen(
            cmd,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
        ) as child:

            def interrupted(
                db: sqlite3.Connection, doc: dict[str, Any], *, creating: bool
            ) -> None:
                nonlocal lost
                insert(db, doc, creating=creating)
                flock(fd, fcntl.LOCK_UN)
                lost = True
                assert child.stdin and child.stdout
                child.stdin.write(b"+")
                child.stdin.flush()
                assert child.stdout.readline() == b"locked\n"

            def conflict(number: int, mode: int) -> None:
                assert number != fd
                # Отказ нужен уже на этой проверке, до следующей пробы
                # освободившегося файла.
                assert child.returncode is None
                try:
                    flock(number, mode)
                except BlockingIOError:
                    if child.poll() is None and lost:
                        child.communicate(b"+", timeout=5)
                        assert child.returncode == 0
                    raise

            try:
                with monkeypatch.context() as m:
                    m.setattr(schema, "insert", interrupted)
                    m.setattr(fcntl, "flock", conflict)
                    with pytest.raises(ValueError, match="Разрыв"):
                        store._transaction(b)
                    assert child.returncode == 0
            finally:
                if child.poll() is None:
                    child.kill()
        with pytest.raises(ValueError, match="прекращено"):
            store.inspect()
    assert before == path.read_bytes()
    with container.locked(root, 7, request(a)) as fresh:
        assert fresh.inspect() == a
        denied(fresh)


def test_revocation_on_exit(tmp_path: Path) -> None:
    root = tmp_path.resolve()
    a, b = fixture_bytes()
    seed(root, a)
    with (
        pytest.raises(RuntimeError, match="Обрыв"),
        container.locked(root, 7, request(a)) as old,
    ):
        assert old.inspect() == a
        raise RuntimeError("Обрыв")
    with container.locked(root, 7, request(a)) as fresh:
        for action in (old.inspect, old.before_calculation, old.before_publication):
            with pytest.raises(ValueError, match="прекращено"):
                action()
        with pytest.raises(ValueError, match="прекращено"):
            old._transaction(b)
        assert fresh.inspect() == a
        fresh.before_calculation()


@pytest.mark.parametrize("damage", ["missing", "corrupt", "instance", "generation"])
def test_coordination(tmp_path: Path, damage: str) -> None:
    root = tmp_path.resolve()
    a, _ = fixture_bytes()
    path = seed(root, a)
    lock = path.parent / "P1"
    before = path.read_bytes()
    with lock.open("r+b") as p1:
        fd = p1.fileno()
        stamp = local._stamp(fd)
        if damage == "missing":
            assert ctypes.CDLL(None).fremovexattr(fd, local._ATTR, 0) == 0
        elif damage == "generation":
            os.pwrite(fd, b"+", lock.stat().st_size)
        elif damage == "corrupt":
            os_result = ctypes.CDLL(None).fsetxattr(fd, local._ATTR, stamp, 64, 0, 4)
            assert os_result == 0
        else:
            local._stamp(fd, bytes([stamp[0] ^ 1]) + stamp[1:])
    header = lock.read_bytes()
    for _ in range(2):
        with (
            pytest.raises((ValueError, OSError)),
            container.locked(root, 7, request(a)),
        ):
            pytest.fail("Недоказанный экземпляр получил допуск")
    assert lock.read_bytes() == header and path.read_bytes() == before
    assert container.view_copy(path, 7).mask == "110000"
