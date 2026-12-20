"""Реляционные ключи единственного корня G1. Без записи игровых пакетов."""

import sqlite3

from .canonical import BLOB_LIMIT, counter, digest, encode, parse, require
from .layout import G1_BYTES, SECTIONS, SEGMENTS, Document

APPLICATION_ID = 0x45554631
# ANY в STRICT сохраняет класс входа до CHECK, без подстановки '0' или 0.0.
_B = """c ANY NOT NULL CHECK(typeof(c)='integer' AND c>=0),
 g ANY NOT NULL CHECK(typeof(g)='integer' AND g=0),
 local ANY NOT NULL CHECK(typeof(local)='integer' AND local=0)"""
_V = _B + ", v ANY NOT NULL CHECK(typeof(v)='integer' AND v IN (0,1))"
_HASH = "TEXT NOT NULL CHECK(length({0})=64 AND {0} NOT GLOB '*[^0-9a-f]*')"
_FK = "FOREIGN KEY(c,g,local,v) REFERENCES Boundary(c,g,local,v)"
_END = " STRICT, WITHOUT ROWID"


def _parts(table: str, codes: tuple[str, ...], count: str) -> str:
    return f"""CREATE TABLE {table}({_V},
 code TEXT NOT NULL CHECK(code IN {codes}),
 revision TEXT NOT NULL CHECK(revision='1'),
 records ANY NOT NULL CHECK(typeof(records)='integer' AND {count}),
 size ANY NOT NULL CHECK(typeof(size)='integer' AND size BETWEEN 1 AND {BLOB_LIMIT}),
 payload BLOB NOT NULL CHECK(length(payload)=size),
 checksum {_HASH.format("checksum")},
 PRIMARY KEY(c,g,local,v,code), {_FK}){_END}"""


DDL = (
    f"""CREATE TABLE Campaign({_B},
 singleton ANY NOT NULL UNIQUE CHECK(typeof(singleton)='integer' AND singleton=1),
 format TEXT NOT NULL CHECK(format='VS1/G1'),
 conditions BLOB NOT NULL CHECK(length(conditions) BETWEEN 1 AND {G1_BYTES}),
 u_hash {_HASH.format("u_hash")},
 authority BLOB NOT NULL CHECK(length(authority) BETWEEN 1 AND {G1_BYTES}),
 auth_hash {_HASH.format("auth_hash")},
 PRIMARY KEY(c), FOREIGN KEY(c,g,local) REFERENCES Branch(c,g,local)
 DEFERRABLE INITIALLY DEFERRED){_END}""",
    f"""CREATE TABLE Branch({_B},
 origin_g ANY CHECK(origin_g IS NULL), origin_local ANY CHECK(origin_local IS NULL),
 origin_v ANY CHECK(origin_v IS NULL), origin_hash TEXT CHECK(origin_hash IS NULL),
 head ANY NOT NULL CHECK(typeof(head)='integer' AND head IN (0,1)),
 head_hash {_HASH.format("head_hash")},
 PRIMARY KEY(c,g,local), FOREIGN KEY(c) REFERENCES Campaign(c),
 FOREIGN KEY(c,origin_g,origin_local,origin_v) REFERENCES Boundary(c,g,local,v),
 FOREIGN KEY(c,g,local,head,head_hash) REFERENCES Boundary(c,g,local,v,checksum)
 DEFERRABLE INITIALLY DEFERRED){_END}""",
    "CREATE INDEX by_origin ON Branch(c,origin_g,origin_local,origin_v)",
    f"""CREATE TABLE Boundary({_V},
 year ANY NOT NULL CHECK(typeof(year)='integer' AND year=v+1),
 closed ANY NOT NULL CHECK(typeof(closed)='integer' AND closed=v),
 kind TEXT NOT NULL CHECK(kind='ready'),
 opening TEXT NOT NULL CHECK(opening='VS1/G1/1/A'||year),
 previous ANY, prev_hash TEXT,
 manifest BLOB NOT NULL CHECK(length(manifest) BETWEEN 1 AND {G1_BYTES}),
 checksum {_HASH.format("checksum")},
 CHECK((v=0 AND previous IS NULL AND prev_hash IS NULL) OR
       (v=1 AND typeof(previous)='integer' AND previous=0 AND prev_hash IS NOT NULL)),
 PRIMARY KEY(c,g,local,v), UNIQUE(c,g,local,v,checksum),
 UNIQUE(c,g,local,opening), UNIQUE(c,g,local,v,opening),
 FOREIGN KEY(c,g,local) REFERENCES Branch(c,g,local),
 FOREIGN KEY(c,g,local,previous,prev_hash) REFERENCES Boundary(c,g,local,v,checksum)){_END}""",
    "CREATE INDEX by_previous ON Boundary(c,g,local,previous,prev_hash)",
    _parts("Section", SECTIONS, "records=1"),
    _parts(
        "Segment",
        SEGMENTS,
        """((code='delivery' AND records=1) OR
         (code='input' AND records=v) OR
         (code='facts' AND records BETWEEN v*8 AND v*12))""",
    ),
    f"""CREATE TABLE Receipt({_V},
 operation TEXT NOT NULL, command TEXT NOT NULL, expected ANY,
 content BLOB NOT NULL CHECK(length(content) BETWEEN 1 AND {G1_BYTES}),
 status TEXT NOT NULL CHECK(status='confirmed'),
 CHECK((v=0 AND operation='start' AND command=CAST(c AS TEXT) AND expected IS NULL) OR
       (v=1 AND operation='plan' AND command='VS1/G1/1/A1' AND typeof(expected)='integer' AND expected=0)),
 PRIMARY KEY(c,g,local,operation,command), UNIQUE(c,g,local,v), {_FK},
 FOREIGN KEY(c,g,local,expected,command) REFERENCES Boundary(c,g,local,v,opening)){_END}""",
    "CREATE INDEX by_opening ON Receipt(c,g,local,expected,command)",
    f"CREATE TABLE Pin({_V}, PRIMARY KEY(c,g,local,v), {_FK}){_END}",
)


def create(db: sqlite3.Connection) -> None:
    require(db.in_transaction, "Схема только внутри транзакции")
    db.execute(f"PRAGMA application_id={APPLICATION_ID}")
    db.execute("PRAGMA user_version=1")
    for sql in DDL:
        db.execute(sql)


def insert(db: sqlite3.Connection, doc: Document, *, creating: bool) -> None:
    """Только свободные ключи проверенного каркаса. SQL задаёт сам адаптер."""
    require(db.in_transaction, "Нет транзакции")
    v = 0 if creating else 1
    item = doc["history"][v]
    header = item["header"]
    c = int(header[1])
    key = (c, 0, 0, v)
    if creating:
        db.execute(
            "INSERT INTO Campaign VALUES (?,0,0,1,'VS1/G1',?,?,?,?)",
            (
                c,
                encode(doc["campaign"]),
                header[9],
                encode(doc["auth"][0]),
                doc["auth"][1],
            ),
        )
        db.execute(
            "INSERT INTO Branch VALUES (?,0,0,NULL,NULL,NULL,NULL,0,?)",
            (c, item["hash"]),
        )
    db.execute(
        "INSERT INTO Boundary VALUES (?,?,?,?,?,?,?,?,?,?,?,?)",
        (
            *key,
            v + 1,
            v,
            "ready",
            header[7][1],
            None if creating else 0,
            None if creating else header[8][1],
            encode(header[10]),
            item["hash"],
        ),
    )
    for code, revision, size, count, checksum in header[10]:
        table = "Segment" if code in SEGMENTS else "Section"
        db.execute(
            f"INSERT INTO {table} VALUES (?,?,?,?,?,?,?,?,?,?)",
            (
                *key,
                code,
                revision,
                int(count),
                int(size),
                encode(item["parts"][code]),
                checksum,
            ),
        )
    receipt = header[11]
    db.execute(
        "INSERT INTO Receipt VALUES (?,?,?,?,?,?,?,?,?)",
        (
            *key,
            receipt[0],
            str(c) if creating else receipt[1][1],
            None if creating else 0,
            encode(receipt),
            receipt[8],
        ),
    )
    if not creating:
        moved = db.execute(
            "UPDATE Branch SET head=1,head_hash=? WHERE c=? AND head=0 AND head_hash=?",
            (item["hash"], c, header[8][1]),
        )
        require(moved.rowcount == 1, "Не найдена голова V0")


def check(db: sqlite3.Connection) -> None:
    require(db.in_transaction, "Нет снимка")
    require(
        db.execute("PRAGMA application_id").fetchall() == [(APPLICATION_ID,)]
        and db.execute("PRAGMA user_version").fetchall() == [(1,)],
        "Метка SQLite",
    )
    entries = db.execute("SELECT sql FROM sqlite_schema WHERE sql IS NOT NULL LIMIT 11")
    require(sorted(row[0] for row in entries) == sorted(DDL), "Чужая схема")
    require(
        db.execute("PRAGMA integrity_check(1)").fetchall() == [("ok",)], "Повреждена БД"
    )
    require(db.execute("PRAGMA foreign_key_check").fetchone() is None, "Внешний ключ")


def _blob(raw: bytes) -> object:
    require(type(raw) is bytes and len(raw) <= G1_BYTES, "Длина G1")
    return parse(raw)


def image(db: sqlite3.Connection, campaign: int) -> bytes:
    """Согласованное чтение каркаса для P7. Никакой активации и выдачи O."""
    check(db)
    counter(campaign)
    # Сначала ограничить число строк и суммарный объём. Служебные ссылки
    # и контрольные суммы повторяются в БД, полезные BLOB входят в образ один раз.
    total = 0
    for table, field, lo, hi in (
        ("Campaign", "length(conditions)+length(authority)", 1, 1),
        ("Branch", "0", 1, 1),
        ("Boundary", "length(manifest)", 1, 2),
        ("Section", "length(payload)", 8, 16),
        ("Segment", "length(payload)", 3, 6),
        ("Receipt", "length(content)", 1, 2),
        ("Pin", "0", 0, 0),
    ):
        sizes = db.execute(f"SELECT {field} FROM {table} LIMIT {hi + 1}").fetchall()
        require(lo <= len(sizes) <= hi, "Число строк " + table)
        total += sum(n for (n,) in sizes)
        require(total <= G1_BYTES, "Объём образа G1")
    ((c, g, local, _, _, conditions, u_hash, authority, auth_hash),) = db.execute(
        "SELECT * FROM Campaign"
    )
    require(type(c) is int and c == campaign and (g, local) == (0, 0), "Чужая C/g")
    u = _blob(conditions)
    ((head, head_hash),) = db.execute("SELECT head,head_hash FROM Branch")
    rows = db.execute("SELECT * FROM Boundary ORDER BY v").fetchall()
    require(len(rows) == head + 1, "Неполная цепь")
    history = []
    b = [str(g), str(local)]
    for (
        _,
        _,
        _,
        v,
        year,
        closed,
        kind,
        opening,
        prev,
        prior,
        manifest,
        checksum,
    ) in rows:
        key = [str(c), b, str(v)]
        previous = "absent" if prev is None else [[str(c), b, str(prev)], prior]
        ((receipt,),) = db.execute("SELECT content FROM Receipt WHERE v=?", (v,))
        parts = {}
        for table in ("Section", "Segment"):
            for code, rev, count, size, data, h in db.execute(
                f"SELECT code,revision,records,size,payload,checksum FROM {table} WHERE v=?",
                (v,),
            ):
                part = _blob(data)
                require(
                    type(part) is list
                    and count == len(part)
                    and size == len(data)
                    and h == digest([code, rev, part]),
                    "Строка части " + code,
                )
                parts[code] = part
        header = [
            "sha256-1",
            *key,
            kind,
            str(year),
            str(closed),
            [key, opening],
            previous,
            u_hash,
            _blob(manifest),
            _blob(receipt),
        ]
        history.append(dict(parts=parts, header=header, hash=checksum))
    return encode(
        dict(
            auth=[_blob(authority), auth_hash],
            campaign=u,
            history=history,
            pins=[],
            branch=[str(c), b, "absent", [str(c), b, str(head)], head_hash],
        )
    )
