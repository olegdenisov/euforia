"""Канон PF07-D03. Здесь нет выбора редакции или знания о движениях."""

import hashlib
import json
import math
import re
from fractions import Fraction
from typing import NoReturn

FILE_LIMIT = 256 << 20
BLOB_LIMIT = 8 << 20
MAX_COUNTER = (1 << 63) - 1
_MAGNITUDE = 10**1024
_DECIMAL = re.compile(r"0|-?[1-9][0-9]{0,1023}")
_ESCAPES = {i: f"\\u{i:04x}" for i in range(32)} | {34: '\\"', 92: "\\\\"}


def require(condition: bool, detail: str) -> None:
    if not condition:
        raise ValueError(detail)


def decimal(value: int) -> str:
    require(type(value) is int and -_MAGNITUDE < value < _MAGNITUDE, "Разрядность")
    return str(value)


def integer(text: object) -> int:
    require(type(text) is str and _DECIMAL.fullmatch(text) is not None, "Целое")
    return int(str(text))


def counter(value: int, *, year: bool = False) -> int:
    require(type(value) is int and int(year) <= value <= MAX_COUNTER, "Счётчик")
    return value


def _normalized(a: int, b: int) -> None:
    # При a = 0 НОД равен b, поэтому допустим только 0/1.
    require(b > 0 and math.gcd(a, b) == 1, "Ненормализованная дробь")


def pair(value: Fraction) -> list[str]:
    require(type(value) is Fraction, "Точная дробь")
    a, b = value.numerator, value.denominator
    result = [decimal(a), decimal(b)]
    _normalized(a, b)
    return result


def rational(values: object) -> Fraction:
    if type(values) is not list or len(values) != 2:
        raise ValueError("Пара")
    a, b = map(integer, values)
    _normalized(a, b)
    return Fraction(a, b)


def encode(value: object) -> bytes:
    out = bytearray()

    def emit(chunk: bytes) -> None:
        require(len(out) + len(chunk) <= BLOB_LIMIT, "Размер BLOB")
        out.extend(chunk)

    def string(s: str) -> None:
        require(len(s) + len(out) + 2 <= BLOB_LIMIT, "Длина строки")
        emit(b'"')
        for offset in range(0, len(s), 8192):
            emit(s[offset:offset+8192].translate(_ESCAPES).encode("utf-8"))
        emit(b'"')

    def visit(x: object, depth: int) -> None:
        if type(x) is str:
            string(x)
        elif type(x) is bool:
            emit(b"true" if x else b"false")
        elif type(x) is list or type(x) is dict:
            require(depth < 32 and len(x) <= 100_000, "Размер коллекции")
            if type(x) is dict:
                require(all(type(k) is str and k.isascii() for k in x), "Ключ")
                emit(b"{")
                for i, key in enumerate(sorted(x)):
                    if i:
                        emit(b",")
                    string(key)
                    emit(b":")
                    visit(x[key], depth + 1)
                emit(b"}")
            else:
                emit(b"[")
                for i, item in enumerate(x):
                    if i:
                        emit(b",")
                    visit(item, depth + 1)
                emit(b"]")
        else:
            raise ValueError("Тип вне канона")

    visit(value, 0)
    return bytes(out)


def digest(value: object) -> str:
    return hashlib.sha256(encode(value)).hexdigest()


def _bounds(raw: bytes) -> None:
    # Первый проход без строк, объектов и рекурсии. Запятые внутри строк
    # пропускаем вместе с экранированными кавычками и обратными косыми.
    counts: list[int] = []
    quoted = False
    for hit in re.finditer(rb'\\[\s\S]|["{},\[\]]', raw):
        token = hit[0]
        if token == b'"':
            quoted = not quoted
        elif not quoted and len(token) == 1:
            if token in (b"[", b"{"):
                require(len(counts) < 32, "Глубина")
                counts.append(1)
            elif token == b",":
                require(bool(counts) and counts[-1] < 100_000, "Ширина")
                counts[-1] += 1
            else:
                require(bool(counts), "Лишняя скобка")
                counts.pop()
    require(not quoted and not counts, "Обрыв")


def _pairs(items: list[tuple[str, object]]) -> dict[str, object]:
    result: dict[str, object] = {}
    for key, value in items:
        require(key not in result, "Повтор ключа")
        result[key] = value
    return result


def _forbidden(_: str) -> NoReturn:
    raise ValueError("Число JSON")


def parse(raw: bytes) -> object:
    require(type(raw) is bytes and 0 < len(raw) <= BLOB_LIMIT, "Размер или тип BLOB")
    _bounds(raw)
    value: object = json.loads(raw.decode("utf-8"), object_pairs_hook=_pairs,
                               parse_int=_forbidden, parse_float=_forbidden,
                               parse_constant=_forbidden)
    require(encode(value) == raw, "Неканонические байты")
    return value
