"""Доверенный вход P7 одной поставки. Данные кампании не задают пути и имена."""

import hashlib
import os
import stat
import sys
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from threading import Lock
from types import ModuleType
from typing import Any

# Одна опись поставки G1/1. Менять только при проверке новой поставки.
# BEGIN
_FILES = {
    "__init__.py": "6f422c24b428cdaf6cfbe12f81090b288e5f6005e43dbd23f2cc17a560566831",
    "canonical.py": "dac0d37e7ad73772e7c4197bb68fa5d716b5d899a119d043d26f45ab0dfbf745",
    "layout.py": "9e50d071124a19a2d436e8f733278fd16ffed95040e4d59763bd8e4c2bd85a9e",
    "identity.py": "c451482c1ba3ec9dbf54d619d4a454c37889013c6841a520a93ba26bb0c8ec41",
    "quantities.py": "888bcb9c9cb1f145c6b72c530dbc5c0c142aa50450e63ee1f84c13c666b3dfe9",
    "scheduler.py": "9b366823186b22a3e94dc523365809760ba41c4d2780ad069e6ca5ed07fa4c85",
    "g1.py": "ec7cd037b084a685583cdd9b595572ad088d644c710062d0c3bcf5ebac2442ff",
    "operations.py": "7d1100c70b23799ad3f5c9b3b5bb93b13931f86cf738a1968bfdb040a2455dee",
    "simulation.py": "5413051881c2cb464806dc73bb574396c674757dd765d322bcb270ea7d48589c",
    "application.py": "8072fd778feb95e5701eb8a30cf7f56d9b0609c0cbccc05d9116699131284b88",
    "g1_validation.py": "d1a0f1e1fec4dfd176fb9a974601ec4156c8d75a1ba19ffefe9a2a35313fb7c8",
    "codec.py": "456e0999ea5a71f0f7abbe77b8c995fa0b003be747fb1c93149a3f0350db9aa9",
    "future.py": "09e016cf25b583e91c710fa2989fcc56ec6a4e52da2bdda1d0720cab64c543a1",
    "history.py": "8d893be0d1d34b818d5ccda2699df302c49b67806e2c6a0375c1a746b9cac4bf",
    "definitions": "4068ff09b6b5953dbb7a58034258bda5fff9a46b549f5717dd3530626fbde48d",
    "g1.json": "ddc7f75abb5e86f9e2eae69c08ebc6f20650b49dfcdc9178808bd1332fe83952",
}
# END

_READER = ("__init__", "canonical", "layout")
_MODEL = ("identity", "quantities", "scheduler", "g1", "operations", "simulation",
          "application", "g1_validation", "codec")
_PACKAGE = "_euforia_g1_verified"
_LOCK = Lock()


@dataclass(frozen=True, slots=True)
class Access:
    """Условия вызывающего приложения. Матрица совместимости сама прав не выдаёт."""

    live: bool = False
    external: bool = True
    head: bool = False
    future: bool = False
    path: bool = False
    export: bool = False


@dataclass(frozen=True, slots=True)
class Selection:
    structural: bool = False
    restored: tuple[Any, Any] | None = None
    choice: Callable[[Any, int], Any] | None = None
    prepare: Callable[[Any, Any], Any] | None = None
    export: bool = False

    @property
    def mask(self) -> str:
        return "".join("1" if allowed else "0" for allowed in (
            self.structural, self.restored is not None, self.choice is not None,
            self.prepare is not None, self.export, False,
        ))


def _sources(directory: Path) -> dict[str, bytes]:
    result: dict[str, bytes] = {}
    if directory.resolve() != directory.absolute():
        return result
    for name, expected in _FILES.items():
        path = directory / name
        try:
            if not stat.S_ISREG(path.lstat().st_mode):
                continue
            with open(path, "rb", opener=lambda p, f: os.open(p, f | os.O_NOFOLLOW)) as source:
                buffer = source.read(1 << 20)
        except OSError:
            continue
        if hashlib.sha256(buffer).hexdigest() == expected:
            result[name] = buffer
    return result


def assess(raw: bytes, access: Access = Access(), *, directory: Path = Path(__file__).parent) -> Selection:
    """Обычное открытие G1. Отсутствующий исполнитель закрывает только своё действие."""
    if (sys.implementation.name != "cpython" or sys.version_info[:3] not in ((3, 14, 11), (3, 15, 3))
            or type(raw) is not bytes or type(access) is not Access
            or any(type(x) is not bool for x in (access.live, access.external, access.head,
                                                access.future, access.path, access.export))):
        return Selection()
    with _LOCK:
        if any(n == _PACKAGE or n.startswith(_PACKAGE + ".") for n in tuple(sys.modules)):
            return Selection()
        sources = _sources(directory)
        if not all(name + ".py" in sources for name in _READER):
            return Selection()
        registered: list[str] = []

        def load(name: str) -> ModuleType:
            key = _PACKAGE if name == "__init__" else f"{_PACKAGE}.{name}"
            module = ModuleType(key)
            module.__package__ = _PACKAGE
            if key == _PACKAGE:
                module.__path__ = []
            file = name + ".py"
            module.__file__ = str(directory / file)
            registered.append(key)
            sys.modules[key] = module
            exec(compile(sources[file], module.__file__, "exec", dont_inherit=True), vars(module))
            return module

        try:
            for name in _READER:
                reader = load(name)
            try:
                obj = reader.read(raw)
            except ValueError:
                return Selection()
            if ("definitions" not in sources or "g1.json" not in sources
                    or not all(name + ".py" in sources for name in _MODEL)):
                return Selection(True)
            for name in _MODEL:
                codec = load(name)
            try:
                restored = codec._restore(obj)
            except (ValueError, TypeError, PermissionError):
                return Selection()
            live = access.live and not access.external
            choice = prepare = None
            if live and access.head and access.future and "future.py" in sources:
                choice = load("future").choice
            if live and access.path and "history.py" in sources:
                prepare = load("history").prepare
            return Selection(True, restored, choice, prepare, live and access.export)
        finally:
            for key in reversed(registered):
                del sys.modules[key]
