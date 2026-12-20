"""Закрытый вход G1. Владение не означает ни готовности P6, ни успеха записи."""

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager
from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

from . import schema
from .canonical import encode, require
from .layout import envelope, read
from .local import Owner, directory_barrier, ownership, regular
from .p7 import Selection, assess
from .sqlite_profile import connection, verify


def _snapshot(db: sqlite3.Connection, campaign: int, request_hash: str | None) -> bytes:
    raw = schema.image(db, campaign)
    if request_hash is not None:
        doc = read(raw)
        require(
            doc["history"][0]["header"][11][7] == request_hash,
            "Резервирование другого запроса",
        )
    selected = assess(raw)
    require(selected.restored is not None, "Не подтверждён полный образ G1")
    return raw


def view_copy(path: Path, campaign: int) -> Selection:
    """Изолированное чтение только чистой копии. Нет пути к разрешению исхода."""
    with connection(path, copy=True) as (db, fd):
        db.execute("BEGIN")
        raw = schema.image(db, campaign)
        verify(db, path, fd, copy=True)
        result = assess(raw)
        db.execute("ROLLBACK")
        return result


@dataclass(frozen=True, slots=True)
class Unconfirmed:
    """Технический результат. Ни одна из сборок PF-03 не доказывает все сбросы."""

    candidate: bytes


def _append_only(
    action: int,
    table: str | None,
    column: str | None,
    database: str | None,
    origin: str | None,
) -> int:
    if action in (sqlite3.SQLITE_READ, sqlite3.SQLITE_SELECT):
        return sqlite3.SQLITE_OK
    if database == "main" and origin is None:
        if action == sqlite3.SQLITE_INSERT and table in (
            "Campaign",
            "Branch",
            "Boundary",
            "Receipt",
            "Section",
            "Segment",
        ):
            return sqlite3.SQLITE_OK
        if (
            action == sqlite3.SQLITE_UPDATE
            and table == "Branch"
            and column in ("head", "head_hash")
        ):
            return sqlite3.SQLITE_OK
    return sqlite3.SQLITE_DENY


class Container:
    def __init__(self, owner: Owner, *, new: bool = False) -> None:
        self._fresh = new
        self._owner = owner
        self._head: bytes | None = None

    def _check(self, db: sqlite3.Connection, fd: int) -> bytes:
        try:
            verify(db, self._owner.path, fd)
            return self._owner.check()
        except BaseException:
            self._owner.revoke()
            raise

    def inspect(self) -> bytes:
        """Проверка оригинала при входе и восстановлении. Не решает судьбу ключа."""
        self._head = None
        owner = self._owner
        mark = owner.check()
        with connection(owner.path) as (db, fd):
            db.execute("BEGIN")
            self._check(db, fd)
            raw = _snapshot(db, owner.campaign, owner.request_hash)
            self._check(db, fd)
            db.execute("ROLLBACK")
        owner.barriers()
        require(owner.check() == mark, "Изменилось основание допуска")
        # Утраченная или спорная попытка не очищается успешным чтением.
        if mark == b"+" + sha256(raw).digest():
            self._head = raw
        return raw

    def _admitted(self) -> bytes:
        mark = self._owner.check()
        if self._head is None or mark != b"+" + sha256(self._head).digest():
            self._head = None
            raise PermissionError("Вход закрыт до установления исхода P6")
        return self._head

    def before_calculation(self) -> None:
        self._admitted()

    def before_publication(self) -> None:
        self._admitted()

    def _transaction(self, candidate: bytes, *, creating: bool = False) -> Unconfirmed:
        """Закрытая техническая фаза до подтверждения. Только временные данные T12.

        Возвращает прочитанные байты кандидата для сверки. Не подтверждает
        переключение. Нативный unix скрывает отказ F_FULLFSYNC за fsync,
        поэтому эти сборки не включены в поддерживаемые профили записи.
        """
        owner = self._owner
        before = None if creating else self._admitted()
        self._head = None
        mark = owner.check()
        if creating:
            require(
                self._fresh
                and mark == b"?" + bytes(32)
                and owner.path.stat().st_size == 0,
                "Нельзя повторить создание",
            )
        self._fresh = False
        with connection(owner.path) as (db, fd):
            self._check(db, fd)
            db.execute("BEGIN IMMEDIATE")
            try:
                require(self._check(db, fd) == mark, "Изменилось основание")
                doc = read(candidate)
                history = doc["history"]
                if before is None:
                    require(
                        len(history) == 1
                        and owner.path.stat().st_size == 0
                        and db.execute("SELECT 1 FROM sqlite_schema LIMIT 1").fetchone()
                        is None,
                        "Создание требует пустого места и одной V0",
                    )
                else:
                    current = _snapshot(db, owner.campaign, owner.request_hash)
                    require(current == before, "Изменилась проверенная голова")
                    # Каркас первой V включает прежнюю голову, У, М и квитанцию.
                    prefix = envelope(doc["campaign"], [history[0]["parts"]])
                    require(
                        len(history) == 2 and encode(prefix) == current,
                        "Допустимо только добавление V1 к исходной V0",
                    )
                owner.pending()
                if creating:
                    schema.create(db)
                self._check(db, fd)
                changes = db.total_changes
                db.set_authorizer(_append_only)
                try:
                    schema.insert(db, doc, creating=creating)
                finally:
                    db.set_authorizer(None)
                require(db.in_transaction, "Транзакция утрачена")
                self._check(db, fd)
                raw = _snapshot(db, owner.campaign, owner.request_hash)
                require(raw == candidate, "Записан другой образ")
                # 8 секций, 3 сегмента, V и Receipt, плюс C и B либо сдвиг головы.
                require(
                    db.total_changes - changes == (15 if creating else 14),
                    "Лишнее изменение строк G1",
                )
                self._check(db, fd)
                # unix может скрыть EIO на fsync каталога создаваемого журнала.
                # При cache_spill=0 страницы БД ещё не менялись.
                regular(Path(str(owner.path) + "-journal"))
                directory_barrier(owner.directory)
                self._check(db, fd)
                db.execute("COMMIT")
            except BaseException:
                if db.in_transaction:
                    db.execute("ROLLBACK")
                raise
        owner.barriers()
        return Unconfirmed(raw)


@contextmanager
def locked(
    root: Path, campaign: int, request_hash: str, *, new: bool = False
) -> Iterator[Container]:
    with ownership(root, campaign, request_hash, new=new) as owner:
        yield Container(owner, new=new)
