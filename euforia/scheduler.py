"""Проверка единственного маршрута G1. Вызовы остаются явными."""

# Порядок задаёт обязательного предшественника. Дополнительные входы
# обозначают доступные срезы, включая исходное условие вместо E.04.
_POINTS = (
    "B.01", "B.04", "F.01", "F.02", "G.03",
    "H.03", "H.04", "A2.01", "A2.04", "H.06",
)
_SOURCES = {
    "B.01": ("A1",),
    "B.04": ("B.01",),
    "F.01": ("A1", "B.01", "B.04"),
    "F.02": ("F.01",),
    "G.03": ("A1", "B.04", "F.02"),
    "H.03": ("A1", "F.02", "G.03"),
    "H.04": ("B.04", "F.02", "G.03", "H.03"),
    "A2.01": ("B.01", "H.03", "H.04"),
    "A2.04": ("A1", "F.02", "H.04", "A2.01"),
    "H.06": ("A1", *_POINTS[:-1]),
}


class G1Order:
    def __init__(self) -> None:
        ready = {"A1"}
        for point in _POINTS:
            if point in ready or point not in _SOURCES:
                raise ValueError(f"Неверная точка G1 {point}")
            for source in _SOURCES[point]:
                if source not in ready:
                    raise ValueError(f"Недоступное чтение {source} → {point}")
            ready.add(point)
        self.index = 0

    def enter(self, point: str) -> None:
        if self.index >= len(_POINTS) or point != _POINTS[self.index]:
            raise ValueError(f"Нарушен порядок G1 перед {point}")
        self.index += 1

    def finish(self) -> None:
        if self.index != len(_POINTS):
            raise ValueError("Неполный переход G1")
