"""Доверенный рабочий каталог G1 на локальном томе PF-04, macOS arm64."""

import ctypes
import fcntl
import os
import re
import select
import stat
import sys
from collections.abc import Iterator
from contextlib import closing, contextmanager
from dataclasses import dataclass, field, replace
from hashlib import sha256
from pathlib import Path
from threading import Event, get_ident

from .canonical import FILE_LIMIT, counter, require

# Darwin, sys/event.h. Python экспортирует EVFILT_VNODE, но не NOTE_FUNLOCK.
_NOTE_FUNLOCK = 0x100
_EXCLUSIVE = fcntl.LOCK_EX | fcntl.LOCK_NB
_DIR = os.O_DIRECTORY | os.O_RDONLY | os.O_NOFOLLOW
_FILE = os.O_RDWR | os.O_NOFOLLOW | os.O_NONBLOCK
_NEW = os.O_CREAT | os.O_EXCL
_ATTR = b"org.euforia.g1.instance"


def local(path: Path) -> None:
    require(sys.platform == "darwin" and os.uname().machine == "arm64", "Среда PF-03")
    require(
        path.is_absolute() and path.resolve(strict=True) == path,
        "Путь с перенаправлением",
    )
    # Только тот же локальный APFS, что и /private/tmp в PF-04.
    require(path.stat().st_dev == os.stat("/private/tmp").st_dev, "Другой том")


def regular(path: Path) -> os.stat_result:
    info = path.lstat()
    require(
        stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "Не единственное имя файла"
    )
    require(info.st_size <= FILE_LIMIT, "Размер файла")
    return info


def flush(fd: int, *, directory: bool = False) -> None:
    if directory:
        os.fsync(fd)
    fcntl.fcntl(fd, fcntl.F_FULLFSYNC)


def directory_barrier(path: Path) -> None:
    fd = os.open(path, _DIR)
    try:
        flush(fd, directory=True)
    finally:
        os.close(fd)


def _identity(s: os.stat_result) -> tuple[int, int, float]:
    return s.st_dev, s.st_ino, s.st_birthtime


def _stamp(fd: int, value: bytes | None = None, *, create: bool = False) -> bytes:
    """Атрибут P1 вне тела счётчика. Отсутствие не означает чистого открытия.

    Darwin не экспортирует f[get/set]xattr через os. Используем только API
    системы на уже заблокированном дескрипторе. 2 — CREATE, 4 — REPLACE.
    """
    libc = ctypes.CDLL(None, use_errno=True)
    if value is not None:
        put = libc.fsetxattr
        put.argtypes = [
            ctypes.c_int,
            ctypes.c_char_p,
            ctypes.c_char_p,
            ctypes.c_size_t,
            ctypes.c_uint32,
            ctypes.c_int,
        ]
        put.restype = ctypes.c_int
        if put(fd, _ATTR, value, len(value), 0, 2 if create else 4) != 0:
            raise OSError(ctypes.get_errno(), "Атрибут P1")
        flush(fd)
    get = libc.fgetxattr
    get.argtypes = [
        ctypes.c_int,
        ctypes.c_char_p,
        ctypes.c_void_p,
        ctypes.c_size_t,
        ctypes.c_uint32,
        ctypes.c_int,
    ]
    get.restype = ctypes.c_ssize_t
    buf = ctypes.create_string_buffer(65)
    size = get(fd, _ATTR, buf, len(buf), 0, 0)
    if size < 0:
        raise OSError(ctypes.get_errno(), "Нет подтверждения P1")
    require(size == 65 and (value is None or value == buf.raw), "Атрибут P1")
    return buf.raw


def _event(fd: int, flags: int) -> select.kevent:
    return select.kevent(
        fd, filter=select.KQ_FILTER_VNODE, flags=flags, fflags=_NOTE_FUNLOCK
    )


@contextmanager
def _exclusive(lock: Path, new: bool) -> Iterator[tuple[int, select.kqueue]]:
    """Единственный захват. Наблюдение действует до отзыва допуска."""
    with closing(select.kqueue()) as watch:
        fd = os.open(lock, _FILE | (_NEW if new else 0), 0o600)
        registered = False
        try:
            watch.control([_event(fd, select.KQ_EV_ADD | select.KQ_EV_CLEAR)], 0, 0)
            registered = True
            fcntl.flock(fd, _EXCLUSIVE)
            yield fd, watch
        finally:
            # При внешнем закрытии fd ядро удаляет регистрацию. В этом
            # случае не закрываем другой файл, получивший тот же номер.
            owned = True
            try:
                if registered:
                    watch.control([_event(fd, select.KQ_EV_DELETE)], 0, 0)
            except FileNotFoundError:
                owned = False
            finally:
                if owned:
                    os.close(fd)


@dataclass(frozen=True, slots=True)
class Owner:
    directory: Path
    campaign: int
    request_hash: str
    _fd: int
    _watch: select.kqueue
    pid: int
    binding: bytes
    thread: int = field(default_factory=get_ident)
    _revoked: Event = field(default_factory=Event)

    @property
    def path(self) -> Path:
        return self.directory / f"{self.campaign}-0"

    def _identity(self) -> bytes:
        lock = self.directory / "P1"
        local(self.directory)
        require(
            os.getpid() == self.pid
            and get_ident() == self.thread
            and self.directory.name == str(self.campaign),
            "Владелец C",
        )
        current = regular(lock)
        require(os.path.samestat(current, os.fstat(self._fd)), "Подмена P1")
        header = _header(self.campaign, self.request_hash)
        # В G1 допустим только нулевой хвост. Отказать и при единственной метке.
        require(
            current.st_size == len(header)
            and os.pread(self._fd, len(header), 0) == header,
            "Поколение или основание C",
        )
        # Второе открытие проверяет исключительность сейчас. Даже если
        # конкурент уже ушёл, событие об утрате остаётся в очереди.
        other = os.open(lock, _FILE)
        try:
            try:
                fcntl.flock(other, fcntl.LOCK_SH | fcntl.LOCK_NB)
            except BlockingIOError:
                pass
            else:
                raise ValueError("Разрыв владения")
        finally:
            os.close(other)
        # EV_ENABLE без EV_ADD не восстанавливает утраченную регистрацию.
        # Любое событие, включая EV_ERROR, навсегда отзывает этот допуск.
        require(
            not self._watch.control([_event(self._fd, select.KQ_EV_ENABLE)], 1, 0),
            "Разрыв владения",
        )
        db = regular(self.path)
        names = (
            str(self.directory),
            _identity(self.directory.stat()),
            _identity(current),
            _identity(db),
        )
        return sha256(header + repr(names).encode()).digest()

    def revoke(self) -> None:
        self._revoked.set()

    def check(self) -> bytes:
        require(not self._revoked.is_set(), "Владение прекращено")
        try:
            return self._check()
        except BaseException:
            self.revoke()
            raise

    def _check(self) -> bytes:
        require(self.binding == self._identity(), "Изменился рабочий экземпляр")
        stamp = _stamp(self._fd)
        require(
            stamp[:32] == self.binding
            and (stamp[32:] == b"?" + bytes(32) or stamp[32:33] == b"+"),
            "Подмена экземпляра",
        )
        return stamp[32:]

    def pending(self) -> None:
        self.check()
        _stamp(self._fd, self.binding + b"?" + bytes(32))
        directory_barrier(self.directory)

    def barriers(self) -> None:
        """Только после закрытия последнего соединения SQLite."""
        self.check()
        fd = os.open(self.path, _FILE)
        try:
            require(
                os.path.samestat(regular(self.path), os.fstat(fd)), "Подмена при сбросе"
            )
            flush(fd)
        finally:
            os.close(fd)
        directory_barrier(self.directory)
        self.check()


def _header(campaign: int, request_hash: str) -> bytes:
    require(re.fullmatch("[0-9a-f]{64}", request_hash) is not None, "Хеш старта")
    return f"G1/1|{counter(campaign)}|{request_hash}\n".encode("ascii")


@contextmanager
def ownership(
    root: Path, campaign: int, request_hash: str, *, new: bool = False
) -> Iterator[Owner]:
    """Резервирование места и владение. Создания данных кампании здесь нет."""
    header = _header(campaign, request_hash)
    local(root)
    directory = root / str(campaign)
    if new:
        directory.mkdir(mode=0o700)
        directory_barrier(root)
    local(directory)
    require(
        directory.stat().st_uid == os.geteuid()
        and directory.stat().st_mode & 0o077 == 0,
        "Нужен закрытый каталог владельца",
    )
    lock = directory / "P1"
    if not new:
        regular(lock)
    with _exclusive(lock, new) as (fd, watch):
        owner = Owner(directory, campaign, request_hash, fd, watch, os.getpid(), b"")
        if new:
            require(os.write(fd, header) == len(header), "Обрыв резервирования")
            flush(fd)
            directory_barrier(directory)
            empty = os.open(owner.path, _FILE | _NEW, 0o600)
            try:
                flush(empty)
            finally:
                os.close(empty)
            directory_barrier(directory)
        try:
            owner = replace(owner, binding=owner._identity())
            if new:
                _stamp(fd, owner.binding + b"?" + bytes(32), create=True)
                directory_barrier(directory)
            owner.check()
            yield owner
        finally:
            owner.revoke()
