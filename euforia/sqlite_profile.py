"""Два проверенных комплекта PF-03. Явная unix VFS, без расширений."""

import fcntl
import os
import sqlite3
import sys
from collections.abc import Iterator
from contextlib import closing, contextmanager
from hashlib import sha256
from pathlib import Path

from .canonical import FILE_LIMIT, require
from .layout import G1_BYTES
from .local import local, regular

_SOURCE = "2026-12-07 14:18:39 c63252be05c68d554991a6c822b67595ea358916c16f2c27d1c611000e56a985"
_OPTIONS = {
    (3, 14, 11): "5cc591c3dcb8607fac14206c54443043fc0aef33ad87ec31f82c68215abd4d60",
    (3, 15, 3): "2a2e60afb95a8b37613ff0a305e4675629244181ebc2898e95d6cb5f0f608ec2",
}
SETTINGS = dict(
    fullfsync=1,
    trusted_schema=0,
    busy_timeout=200,
    synchronous=3,
    foreign_keys=1,
    read_uncommitted=0,
    cache_spill=0,
    temp_store=2,
)
_CONFIG = {
    sqlite3.SQLITE_DBCONFIG_DEFENSIVE: True,
    sqlite3.SQLITE_DBCONFIG_ENABLE_LOAD_EXTENSION: False,
    sqlite3.SQLITE_DBCONFIG_ENABLE_TRIGGER: False,
    sqlite3.SQLITE_DBCONFIG_ENABLE_VIEW: False,
}


def _build(db: sqlite3.Connection) -> None:
    version = sys.version_info[:3]
    options = sorted(row[0] for row in db.execute("PRAGMA compile_options"))
    fingerprint = sha256("\n".join(options).encode()).hexdigest()
    require(
        sys.implementation.name == "cpython"
        and _OPTIONS.get(version) == fingerprint
        and db.execute("SELECT sqlite_version(),sqlite_source_id()").fetchall()
        == [("3.55.0", _SOURCE)],
        "Сборка SQLite вне PF-04",
    )


def _descriptors(info: os.stat_result) -> list[int]:
    result = []
    for name in os.listdir("/dev/fd"):
        fd = int(name)
        try:
            if os.path.samestat(info, os.fstat(fd)):
                result.append(fd)
        except OSError:
            continue
    return result


def verify(db: sqlite3.Connection, path: Path, fd: int, *, copy: bool = False) -> None:
    main = [(0, "main", str(path))]
    require(
        db.execute("PRAGMA database_list").fetchall()
        in (main, main + [(1, "temp", "")])
        and db.execute("SELECT 1 FROM sqlite_temp_schema LIMIT 1").fetchone() is None,
        "Открыта другая БД",
    )
    info = regular(path)
    require(
        os.path.samestat(info, os.fstat(fd))
        and fcntl.fcntl(fd, fcntl.F_GETPATH, bytes(1024)).split(b"\0", 1)[0]
        == os.fsencode(path),
        "Дескриптор рабочей БД",
    )
    flags = fcntl.fcntl(fd, fcntl.F_GETFL) & os.O_ACCMODE
    require(flags == (os.O_RDONLY if copy else os.O_RDWR), "Режим открытия файла")
    require(
        db.autocommit is True and db.getlimit(sqlite3.SQLITE_LIMIT_ATTACHED) == 0,
        "Режим соединения",
    )
    for flag, state in _CONFIG.items():
        require(db.getconfig(flag) is state, "Защита соединения")
    for key, value in dict(
        SETTINGS, journal_mode="delete", query_only=int(copy)
    ).items():
        require(db.execute("PRAGMA " + key).fetchall() == [(value,)], "Режим " + key)


@contextmanager
def connection(
    path: Path, *, copy: bool = False
) -> Iterator[tuple[sqlite3.Connection, int]]:
    local(path)
    info = regular(path)
    require(not _descriptors(info), "Файл уже открыт в процессе")
    if sys.version_info[:3] not in _OPTIONS:
        raise ValueError("Сборка Python вне PF-03")
    # Даже запрос compile_options способен запустить восстановление журнала.
    # До файла сверить ту же библиотеку в изолированной пустой БД.
    with closing(sqlite3.connect(":memory:", autocommit=True)) as scratch:
        _build(scratch)
    for suffix in ("-wal", "-shm", "-journal"):
        side = Path(str(path) + suffix)
        if os.path.lexists(side):
            require(
                not copy and suffix == "-journal", "Чужой режим или незакрытая копия"
            )
            regular(side)
    if info.st_size and not os.path.lexists(str(path) + "-journal"):
        header = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
        try:
            require(
                os.path.samestat(info, os.fstat(header))
                and os.pread(header, 2, 18) == b"\x01\x01",
                "Режим файла SQLite",
            )
        finally:
            os.close(header)
    # Имя VFS явно обязательное. При отсутствии unix sqlite3_open_v2
    # отказывает. В PF-04 этот выбор дополнительно проверен file_control.
    uri = path.as_uri() + "?mode=" + ("ro" if copy else "rw") + "&vfs=unix"
    db = sqlite3.connect(
        uri, uri=True, autocommit=True, timeout=0.2, cached_statements=0
    )
    try:
        (fd,) = _descriptors(info)
        for flag, state in _CONFIG.items():
            db.setconfig(flag, state)
        db.setlimit(sqlite3.SQLITE_LIMIT_ATTACHED, 0)
        db.setlimit(sqlite3.SQLITE_LIMIT_LENGTH, 2 * G1_BYTES)
        db.setlimit(sqlite3.SQLITE_LIMIT_SQL_LENGTH, 16384)
        for key, value in SETTINGS.items():
            db.execute(f"PRAGMA {key}={value}")
        _build(db)
        if copy:
            db.execute("PRAGMA query_only=ON")
        verify(db, path, fd, copy=copy)
        if not copy:
            (size,) = db.execute("PRAGMA page_size").fetchone()
            limit = FILE_LIMIT // size
            require(
                db.execute(f"PRAGMA max_page_count={limit}").fetchall() == [(limit,)],
                "Страницы БД",
            )
        yield db, fd
    finally:
        db.close()
