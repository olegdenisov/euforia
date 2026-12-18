"""Раскладка PF07-D01–03. Одни и те же позиции для разбора и проекции G1."""

from hashlib import sha256
from typing import Any

from .canonical import counter, digest, encode, integer, parse, require

type Row = list[Any]
type Parts = dict[str, list[Row]]
type Document = dict[str, Any]
SECTIONS = ("cash", "clock", "government", "info", "market", "people", "scene", "stock")
SEGMENTS = ("delivery", "facts", "input")
# Верхняя оценка из формы двух V с четырьмя продажами. Менее 100 переменных
# чисел до 1025 байт, все литералы, хеши, ссылки и знаки вместе менее 24 КиБ.
G1_BYTES = 128 << 10
DATA_HASH = "ddc7f75abb5e86f9e2eae69c08ebc6f20650b49dfcdc9178808bd1332fe83952"
AXES = [
    ["schema", "g1", "1", "28cb08bbf3c28a13d42d139a4376c51761c394507f7e7e7b0e957cc8d6fb0d05"],
    ["format", "g1", "1", "53088330f7d8accb20eabe851894f0be7cd6f9560e757cee58437e7733a1349d"],
    ["domain", "g1", "1", "5df6f9d5479f7866a37b4c97f84ac5f37cbfcd3002de73b039789105c72563f2"],
    ["scenario", "g1", "1", "1f26d280320ef8a53d6684c4a8b53358722da417bda84169f7edd70afcb12ad5"],
    ["rules", "g1", "1", "11790c1dcefb0103fea23d548ee5c4dd20446588c0ac991897c7e65fd95fa226"],
    ["policies", "g1", "1", "d1b1b1a5d19c6fc3f38e4addf1b9bb4c441ea7ec8240b08e6f0023f0550a0ca7"],
    ["order", "g1", "1", "512f0a69545bf87a294526948663d2e55b896342a6b79319c5e9538d034a194f"],
    ["positions", "g1", "1", "cc2a2b55fab6bd7b6f3b1bdff6611bb93fa669da41511336d3469a8084d4d3e5"],
    ["address", "off", "1", "a0f371ee215c81dfc12a8b729bf1190eabbb236cf84e19a972895ded91f591f7"],
    ["algorithm", "off", "1", "7cb5e3407cf98fb3a9f83ddde41991088bf7d4217a40933429c3c6e5d9962b2b"],
    ["transform", "off", "1", "52e41e507c6613cfd5c2738ccd63395f5ff18fa12c961bf78e7d73be942dbd33"],
    ["distributions", "off", "1", "accf6c212038f6a46a2dd86ad146bed9d22c73243c5e3f5fd01d117f4ce4518e"],
    ["mapping", "off", "1", "84905a096ed37e6126f6393c3b0a210a9643ea299f37678b7d12fae70833a650"],
    ["units", "g1", "1", "854c75aa32439912446678d0089f6731b74aba2685951e03b5005be8923b51f8"],
    ["facts", "g1", "1", "27b038f268b72a823720bda2cb9e8f04525d313202e8cbf1b9719f118c7a67d2"],
    ["delivery", "g1", "1", "5e9da294814f810b44eedf75ae5614ad7db6357a029ad9357bc2d3faf752bf48"],
]


def conditions(c: int, data: object) -> Document:
    require(sha256(encode(data) + b"\n").hexdigest() == DATA_HASH, "Данные У")
    return dict(axes=AXES, data=data, profile="VS1/G1", root=[str(counter(c)), ["0", "0"], "0"])


def shape(u: Document, j: int, sales: int) -> Parts:
    """Литералы и ссылки неизменны. Только позиции int, bool и мотивы несут значения."""
    require(j in (0, 1) and 0 <= sales <= 4 * j, "Число продаж")
    root = u["root"]
    c, branch, _ = root
    place, *_, parties, treasury, crown = u["data"]
    (seller, farm, income), (people, house, account) = parties
    v = [c, branch, str(j)]
    year = str(j + 1)
    opening = [v, "VS1/G1/1/A" + year]
    first = [root, "VS1/G1/1/A1"]
    pos = [first, "B.01", "1"]

    def fact(name: str) -> Row | str:
        return [v, "facts", name] if j else "absent"

    parts: Parts = {
        "cash": [[treasury, int, income, int, account, int, fact("close")]],
        "clock": [[opening, year, str(j), str(j), "H.06" if j else "A.04", "B.01",
                   [[v, "input", "1"]] if j else []]],
        "government": [[crown, bool]],
        "info": [[v, "delivery", "A.04"]],
        "market": [[farm, int, int, bool, fact("close")]],
        "people": [[people, int, fact("food")]],
        "scene": [[c, "VS1/G1", fact("continue")]],
        "stock": [[farm, int, house, int, fact("use")]],
        "delivery": [["A.04", opening, year, crown, place, int, int, int, fact("report")]],
        "facts": [],
        "input": [],
    }
    if j:
        why = ("short", "met")
        parts["input"] = [[pos, ["aid", first, crown, place, int]]]
        parts["facts"] = [
            ["bind", "B.04", "V", pos, place, int],
            ["reserve", "F.01", "D", pos, int],
            *[["sale", "F.01", "RDZ", pos, str(i + 1), place, farm, house, treasury, income,
               "1", int, int, int, int, int, int] for i in range(sales)],
            ["close", "F.02", "RD", pos, int, int, why],
            ["use", "G.03", "Z", pos, "1", people, house, int],
            ["food", "G.03", "N", pos, "1", people, int, int, "use"],
            ["continue", "H.03", "K", "1", "food", int],
            ["report", "H.04", "I", [root, "delivery", "A.04"], "food", int, int, int, seller, int, why],
            ["seal", "H.06", "I-Time", opening, "A.04"],
        ]
    return parts


def _match(value: object, pattern: object, code: str) -> None:
    if pattern is int:
        integer(value)
    elif pattern is bool:
        require(type(value) is bool, code)
    elif type(pattern) is tuple:
        require(value in pattern, code)
    elif type(pattern) is list:
        if type(value) is not list or len(value) != len(pattern):
            raise ValueError("Длина " + code)
        for actual, expected in zip(value, pattern, strict=True):
            _match(actual, expected, code)
    else:
        require(value == pattern, code)


def envelope(u: Document, versions: list[Parts]) -> Document:
    """Сборка каркаса из проверенных частей. Хеш результата не входит в Receipt."""
    require(len(versions) in (1, 2), "Число V")
    root = u["root"]
    c, b, _ = root
    auth = ["1", c, "P1", "original", "0", ["reserved", c]]
    history: list[Document] = []
    previous: str | Row = "absent"
    for j, parts in enumerate(versions):
        v = [c, b, str(j)]
        if j:
            pos, request = parts["input"][0]
            receipt = ["plan", request[1], root, request[2], pos, v, [v, "input", "1"],
                       digest(request), "confirmed"]
        else:
            receipt = ["start", c, "absent", "local", "P1", v, "U",
                       digest(["start", c, "local", u]), "confirmed"]
        manifest = [[key, "1", str(len(encode(rows))), str(len(rows)), digest([key, "1", rows])]
                    for key, rows in sorted(parts.items())]
        header = ["sha256-1", *v, "ready", str(j + 1), str(j), parts["clock"][0][0],
                  previous, digest(u), manifest, receipt]
        history.append(dict(header=header, hash=digest(header), parts=parts))
        previous = [v, history[-1]["hash"]]
    return dict(auth=[auth, digest(auth)], branch=[c, b, "absent", *previous],
                campaign=u, history=history, pins=[])


def read(raw: bytes) -> Document:
    require(type(raw) is bytes and len(raw) <= G1_BYTES, "Объём G1")
    obj = parse(raw)
    if type(obj) is not dict:
        raise ValueError("Каркас G1")
    try:
        actual = obj["campaign"]
        u = conditions(integer(actual["root"][0]), actual["data"])
        require(u == actual, "У или вектор")
        history = obj["history"]
        require(type(history) is list and len(history) in (1, 2), "История")
        versions: list[Parts] = []
        for j, item in enumerate(history):
            parts = item["parts"]
            expected = shape(u, j, len(parts["facts"]) - 8 if j else 0)
            require(type(parts) is dict and parts.keys() == expected.keys(), "Состав частей")
            for key, pattern in expected.items():
                _match(parts[key], pattern, key)
            versions.append(parts)
        known = envelope(u, versions)
        for actual_v, expected_v in zip(history, known["history"], strict=True):
            require(actual_v["header"][11] == expected_v["header"][11], "Receipt")
            require(actual_v == expected_v, "Заголовок, предок или опись")
        require(known == obj, "Каркас, основание или голова")
        return known
    except (TypeError, KeyError, IndexError) as error:
        raise ValueError("Неполная структура G1") from error
