# Восстановление играбельной «Эйфории»

## Overview

Цель — привести репозиторий к состоянию, в котором `python3 main.py` запускает полноценную партию: работают все шесть уже написанных событий (`Caravan`, `Vizier`, `Market`, `Distribute`, `Church`, `Inheritance`), добавлены два задуманных (`Marriage`, `War`), игровой цикл корректно считает годы и умеет заканчиваться, а всё поведение покрыто тестами.

Проблема: после перехода с модульных глобальных переменных на инъекцию зависимостей (`Say` → `Ask` → `Data` → `Info` → `Act`) события не были переписаны. Пять из шести ссылаются на несуществующие глобалы и падают при первом же срабатывании, поэтому в `main.py` включён только `Caravan`. Дополнительно есть ошибки в игровом цикле (двойной год), в истории цен (алиасинг словаря), в `Info` (методы без `self`), а тестовая инфраструктура частично неработоспособна.

Результат: единый контракт события, тестируемый игровой цикл, детерминированные экономические модели (цены, недовольство, война) с инъекцией ввода и рандома, зелёный набор тестов, запускаемый одной командой.

## Context (from discovery)

- **Модули**: `main.py` (единственный вход), `say.py`, `ask.py`, `data.py`, `info.py`, `act.py`, `debug.py`; события в `events/` (`event.py`, `caravan.py`, `market.py`, `distribute.py`, `vizier.py`, `church.py`, `inheritance.py`); тесты в `tests/` (`test_ask.py`, `test_events.py`, `test_caravan.py`); `stock.py` — отдельный эксперимент с моделью цен, выполняется при импорте.
- **Рабочий контракт**: `Say(print_func)` → `Ask(say, input_func, random_int_func, random_float_func, random_choice_func)` → `Data(ask)` → `Info(data)` → `Act(data, ask)`; события создаются как `Event(data, say, ask)` и вызываются из списка `events` в `main.py`.
- **Соглашения**: UI/комментарии/коммиты по-русски; `ask.rand(min, max)` — `randrange`, `max` эксклюзивный; `ask.dice(p)` — проценты; `ask.number()` возвращает `(value, error, msg)` и `-1` при ошибке парсинга; `{:n}` требует `ru_RU.utf-8`, лока ставится только в `main.py`.
- **Найденные дефекты** (подтверждены чтением кода и запуском):

| Где | Дефект |
|---|---|
| `main.py` | `act.meet_new_year()` вызывается до цикла и в начале каждой итерации → первый ход съедает два года; `locale.setlocale` без обработки ошибки; собственный дубликат `debug()` (строки 4–6); весь модуль выполняется при импорте, тест не может проверить порядок событий |
| `data.py` | `probability` — мёртвый словарь, `Event.invoke()` его игнорирует; `anger`/`rebels` никогда не меняются; `corn_for_food`/`corn_for_seed` стартуют с 0 → на первом ходу `Vizier` морит голодом всё население |
| `act.py` | `write_down_history` кладёт ссылку на `data.prices`, а не копию → вся история показывает последние цены; `shuffle_price` — `pass`; неиспользуемые импорты |
| `info.py` | `Info(Say)` не вызывает `super().__init__`; `treasury()`/`big_table()` печатают через `print`, минуя инъекцию; `small_table` объявлен без `self` |
| `say.py` | неиспользуемый `import os` (встречается только в комментариях) |
| `events/event.py` | `invoke()` безусловно вызывает `start()`; `start()` — заглушка, а не абстрактный метод; нет `info` для таблиц; `debug` печатает напрямую, минуя `say` |
| `events/market.py` | Глобалы `data/ask/say/act`; `broker()` — `pass`; `manual()` читает `input()` напрямую; `data.money` присваивается внутри цикла по ресурсам; нет проверки на отрицательные остатки |
| `events/distribute.py` | Не импортируется: `default_input_func` не определён; вызывает несуществующий `ask.corn`; модульные `say/data/ask`; посторонний метод `corn()` с глобалами |
| `events/church.py` | Глобалы; зовёт несуществующие `data.treasury()` и `act`; деление на ноль при `money == 0`; состояние (`money`, `buildings`, `price`) — атрибуты класса, а не экземпляра; храм строится при `money > price`, а не `>=` |
| `events/inheritance.py` | Глобалы; зовёт несуществующий `data.print_small_table()`; `random.uniform` вместо `ask.frand` |
| `events/vizier.py` | Не вызывает `super().__init__`; `check_population` считает бегство по населению до голода; `check_rob_caravan/check_rob_church` не существуют; `check_vizier`, `rebels`, `anger` — заглушки/нет; при `money <= 0` жалованье обнуляет долг казны |
| `events/caravan.py` | `profit = year * investment * rand(6, 14)` — прибыль 600–1400 %; `rand(1, investment-1)` падает при `investment == 2`; нет проверки денег при отправке |
| `tests/test_events.py` | `IndentationError` (незакрытый `def`), discovery падает |
| `tests/test_caravan.py` | Бесконечный интерактивный цикл, не unittest |
| `tests/test_ask.py` | 3 теста `corn` в `@skip`, тестируют несуществующий `Ask.corn`; discovery из корня невозможен из-за `sys.path.append('..')` |
| `ask.py` | `EOFError` при пустом stdin; нормализация `strip().lower()` спрятана в дефолтном `input_func`, любая замена обязана её дублировать |
| `stock.py` | 40-летняя симуляция на импорте, `random` не инжектируется |

## Development Approach

- **testing approach**: тесты пишутся в той же задаче, до перехода к следующей; для переписываемых событий и формул — сначала падающий тест, описывающий ожидаемое поведение через инжектированные `input_func`/рандом, затем реализация.
- каждая задача завершается полностью, прежде чем начинается следующая
- маленькие сфокусированные изменения; после каждой задачи игра запускается (`python3 main.py` с ручным вводом) или проверяется smoke-скриптом
- **КРИТИЧНО: каждая задача содержит новые/обновлённые тесты**
  - тесты на новые функции и методы
  - тесты на изменённые функции (успех + ошибки/края)
  - обновление существующих тестов при изменении контракта
- **КРИТИЧНО: все тесты зелёные до начала следующей задачи**
- **КРИТИЧНО: при изменении объёма обновлять этот файл**
- обратная совместимость не требуется: API внутри репозитория можно менять, но `main.py` остаётся единственным входом, а UI-тексты — русскими

## Testing Strategy

- **unit tests**: обязательны в каждой задаче. Единственная поддерживаемая команда — `python3 -m unittest discover -s tests -t . -v` из корня репозитория (после Task 1 `cd tests && python3 -m unittest test_ask` больше не работает).
- **fakes**: `tests/fakes.py` — `ScriptedInput(*answers)` (очередь ответов; исчерпание — `EOFError`, чтобы проверять EOF-политику), `SequenceRandom` с `random()/rint()/choice()/gauss()` для всех инжектируемых функций, `CaptureSay` (запись аргументов). **Все fakes принимают `(*args, **kwargs)`**: `Say.word` вызывает `self.print(end=" ", *args)`.
- **нормализация ввода**: выполняется внутри `Ask` (Task 2), поэтому `ScriptedInput` отдаёт «сырые» строки без `strip().lower()`.
- **локали**: тесты не должны зависеть от `ru_RU.utf-8`. `Info`-тесты форсируют `locale.setlocale(LC_ALL, 'C')` в `setUp` и восстанавливают в `tearDown`; числа в ассертах сравнивать той же локалью или подстроками.
- **e2e**: UI-based e2e в проекте нет. Вместо них — сценарные тесты `python3 -m unittest` на полный год `Game.play_year()` и на партию с скриптованным вводом.
- **smoke** (после каждой задачи): `python3 main.py < /dev/null` — без `timeout` (на macOS его нет) и без трейсбека; EOF трактуется как выход из партии (см. EOF-контракт).

## Progress Tracking

- отмечать выполненное `[x]` сразу по завершении
- новые найденные задачи помечать ➕
- блокеры/отклонения помечать ⚠️
- при изменении объёма обновлять план
- держать план в синхронизации с фактической работой

## Solution Overview

Выбран поэтапный путь (вариант A): сначала инфраструктура и общий каркас, затем события по одному, затем экономика, новые события и документация. Каждый шаг оставляет игру запускаемой.

Ключевые решения:

1. **Структура остаётся плоской**, но упорядоченной: модули в корне, `events/` и `tests/` становятся обычными пакетами (`__init__.py` **пустые**), импорты — явные: `from events.caravan import Caravan`. Это убирает `sys.path.append('./events')` и делает возможным discovery из корня. Новый модуль `prices.py` — в корне.
2. **Единый контракт события**: `Event(data, say, ask, info)`, атрибут `chance` (проценты) и/или переопределённый `should_fire()`, `invoke()` вызывает `start()` только если событие сработало. `Data.probability` удаляется; вероятности задаются таблицей ниже. `main.py` получает `build_events(...)` — единственное место, где перечислены включённые события.
3. **Игровой цикл вынесен в `game.py`** (`Game`), а `main.py` только собирает зависимости, вызывает `build_events`/`Game.play()` и печатает причину окончания. Весь исполняемый код `main.py` — под `if __name__ == "__main__":`, чтобы `build_events` импортировался тестом.
4. **Экономика детерминируема**: `prices.DEFAULT_LIMITS` — единственный источник диапазонов; `Data.limits` — его копия; `Act` владеет экземплярами `Stock` и обновляет `data.prices`. `Ask` получает `random()`, `gauss()`, `randint()` (inclusive) для инъекции.
5. **Недовольство и бунт** считаются в `Vizier` по исходам года; `Game` определяет проигрыш (смерть короля, бунт), наследник продлевает партию. Гнев растёт пропорционально тяжести голода, типичная партия — 10–20 лет.
6. **Долг казны разрешён**: `money` может быть отрицательным (дань), но все события корректно работают с отрицательной казной и долг можно погасить доходами (см. «Долг казны»).
7. **Новые события** `Marriage` и `War` реализуются как обычные `Event` с явными формулами, без новых зависимостей.

## Technical Details

### Контракт события

```python
class Event:
    chance = 100  # вероятность в процентах, раз в год

    def __init__(self, data, say, ask, info):
        self.data, self.say, self.ask, self.info = data, say, ask, info

    def should_fire(self):
        return self.ask.dice(self.chance)

    def invoke(self):
        if self.should_fire():
            self.start()

    def start(self):
        raise NotImplementedError

    def debug(self, msg):
        debug(msg, prefix=self.__class__.__name__)  # из debug.py
```

Событие, которому нужен собственный триггер (`Caravan` в пути, `Church` с динамической вероятностью, `Market` при эмбарго), переопределяет `should_fire()`/`invoke()` и документирует это в docstring. `debug` — единственное исключение из правила «никаких прямых `print`»: он диагностический и пишет в stdout через `debug.py`.

### Вероятности событий

| Событие | `chance` / `should_fire()` |
|---|---|
| `Vizier` | 100 |
| `Distribute` | 100 |
| `Market` | 100; `should_fire()` → `False` при `data.embargo` |
| `Caravan` | 100; внутри `offer` 10 % (отправка), поход продолжается ежегодно |
| `Church` | `should_fire()`: `False` при `money <= 0`, иначе `ask.dice(ask.rand(10, 50))` |
| `Inheritance` | 10 |
| `Marriage` | 15; `should_fire()` → `False`, если `king_age < 18` или `data.married` |
| `War` | 10; `should_fire()` → `False` при `data.year < 3` |

Каждая задача с событием проверяет своё значение тестом.

### Игровой цикл (`game.py`)

```python
class Game:
    def __init__(self, data, say, ask, info, act, events): ...
    def over(self):          # None | "king_died" | "revolt"
    def next_king(self):     # наследник вместо умершего короля
    def play_year(self):     # один год; возвращает False, если игрок вышел
    def play(self):          # цикл; возвращает причину окончания или None
```

- **порядок на год**: `act.meet_new_year()` (ровно один раз) → `info.big_table()` → события в порядке `build_events` → вопрос «Встречаете новый год?» (`ask.yesno(default=True)`) → новогодний бал (если `money > 1000`). Пустой ответ/EOF → выход из партии.
- **порядок событий**: `Vizier` (отчёт и расчёты за прошлый год) → `Distribute` (норма зерна на новый год) → `Market` → `Caravan` → `Church` → `Inheritance` → `Marriage` → `War`. `Distribute` стоит после `Vizier`, потому что `Vizier` отчитывается за уже израсходованное зерно, а `Distribute` выделяет норму на год наступающий. Порядок фиксируется в `build_events()` и проверяется тестом.
- **EOF/выход**: `Ask` при `EOFError` выставляет `self.quit_requested = True`; `Game.play()` и `play_year()` останавливаются, как только флаг поднят. Это гарантирует завершение по `python3 main.py < /dev/null` и выход из любых `while error:`-циклов.
- **`over()` и наследник**: `over()` возвращает `"king_died"`, если `king_hp <= 0`; `play()` при причине `"king_died"` и `data.heir` вызывает `next_king()`, сбрасывает причину и продолжает. Без наследника игра заканчивается. Бунт (`anger >= 100`) наследником не отменяется.
- **`next_king()`**: `king_age = 16`, `king_hp = 10`, `heir = False`, `anger = max(0, anger - 30)`, сообщение «На престол взошёл наследник!».
- **окончание**: `play()` возвращает причину (`"king_died"`/`"revolt"`/`None`), `main()` печатает финальное сообщение и год правления.

### Модель цен (`prices.py`)

- `DEFAULT_LIMITS = {'gold': (800, 2000, 0.1), 'land': (80, 160, 1.0), 'corn': (4, 20, 10.0), 'peasant': (50, 200, 1.0), 'soldier': (100, 300, 0.5)}` — единственный источник диапазонов.
- `Data.limits = copy.deepcopy(prices.DEFAULT_LIMITS)`; `info.big_table()` продолжает читать `data.limits[name][2]` как множитель курса.
- `Stock(min, max, random_func=random.random, randint_func=random.randint, gauss_func=random.gauss)`:
  - `change()`: с вероятностью 0.2 меняет тренд; `delta = |gauss(median, 0.333)| * trend * range`; ограничивает `[min, max]`; сбрасывает `median`/`chance`;
  - `rise(percent)`/`fall(percent)` — резкий тренд перед `change()`;
  - `randint_func` **включает** верхнюю границу (`random.randint`), в отличие от `ask.rand`.
- `Act.__init__` создаёт `self.stocks` из `data.limits` с `ask.random`/`ask.randint`/`ask.gauss`; `make_new_prices()` вызывает `change()` и пишет `data.prices`.
- `prices.py` — библиотека без исполнения при импорте; `stock.py` остаётся демо-скриптом (`from prices import Stock`, 40-летняя симуляция под `if __name__ == "__main__"`).

### `Ask` — дополнения и EOF

- `random()` → `random_func` (по умолчанию `random.random`);
- `gauss(mu, sigma)` → `gauss_func` (по умолчанию `random.gauss`);
- `randint(min, max)` → `randint_func` (по умолчанию `random.randint`, **включая** `max`);
- нормализация ввода внутри `Ask`: `read()` делает `strip().lower()` и ловит `EOFError`, выставляя `quit_requested = True`;
- `number(prompt, max, error_msg=...)`: отрицательные → `(-1, True, "Число не может быть отрицательным!")`; EOF → `(0, False, "")`, чтобы `while error:` завершался;
- `corn(max, prompt="Сколько тонн зерна на еду, сколько на посев?", try_once=False)`: парсит два числа, клипует `seed` под остаток, возвращает `[food, seed]`; EOF/пустой ввод → `[0, 0]`; мусор при `try_once` → `[-1, -1]`. Восстанавливает 3 пропущенных теста.
- `yesno` при EOF возвращает `default`; выход из игры обрабатывается через `quit_requested` в `Game`, а не через семантику `yesno`.

### Недовольство и восстание

В `Vizier.start()` после расчётов, где `population = peasant + soldier` до голода, `severity = famishes / max(1, population)`:

```
anger -= 2                                        # затишье, минимум 0
+ (4 + round(8 * severity)) если famishes > 0     # 4..12 в зависимости от мора
+ 8  если deserters > 0
+ 6  если fugitives > 0
+ 4  если rats_eat > 0
- 3  если births > 0 и famishes == 0
anger = clamp(0, 100)
rebels = min(peasant_after, round(peasant_after * anger / 100))
```

Дополнительно: `Church` при щедром даре (> 40 %) снижает `anger` на 10, при жадном (< 20 %) повышает на 5; `Marriage` снижает на 10 (отказ +5); проигранная война +15; уплаченная дань +5.

`Game.over()`: `king_hp <= 0` → `"king_died"`; `anger >= 100` → `"revolt"`. Типичная партия — 10–20 лет: смерть короля на 10-м году без наследника — штатное окончание, брак и наследник продлевают игру; бунт возможен при хроническом голоде. Это фиксируется сценарным тестом, а не подкруткой HP.

### Долг казны

`data.money` может быть отрицательным — это осознанный долг (например, выплаченная дань):

- `Vizier.check_army`: ставка `soldiers * 10`; выплата `allowance = min(rate, max(0, money))`; недоплата считается от полной ставки → дезертиры; при отрицательной казне `allowance = 0`, и `money` **не обнуляется** (регресс на текущее `money -= money`);
- `Market`: покупки запрещены при `money <= 0` и при `cost > money`; продажи разрешены всегда и выводят казну из минуса;
- `Church`: `should_fire()` → `False` при `money <= 0`;
- `Caravan`: отправка только при `money > 0`;
- `Inheritance`, `Marriage` (приданое), победа в войне, прибыль каравана — источники восстановления бюджета;
- `info.big_table()`/`treasury()` показывают отрицательную казну как есть.

Тесты обязательны: дань больше казны → `money < 0`; `Vizier` не обнуляет долг; продажа ресурса выводит казну в плюс; при отрицательной казне `Market` не даёт покупать, `Church`/`Caravan` не запускаются.

### Брак (`Marriage`)

- `chance = 15`; `should_fire()` → `False` при `king_age < 18` или `data.married`.
- Приданое: `money += rand(500, 3000)`, `gold += rand(5, 50)`, `married = True`, `anger -= 10`.
- Пока `married and not heir`: с вероятностью 25 % в год `heir = True` («Родился наследник!»).
- Отказ: `anger += 5`.
- Наследник расходуется `Game.next_king()` при смерти короля.

### Война (`War`)

- `chance = 10`, `should_fire()` → `False` при `data.year < 3`.
- Посол требует дань `tribute = round(money * 0.3) + 1000`.
- Уплата разрешена **всегда**, даже если `tribute > money` → `money -= tribute` (долг), `anger += 5`.
- Отказ: бой. `strength = soldiers * 2 + max(0, money) // 100`; `enemy = rand(100, 100 + year * 25)`.
  - победа (`strength >= enemy`): `gold += rand(10, 60)`, `land += rand(10, 50)`, `anger -= 5`;
  - поражение: `soldiers -= round(soldiers * frand(0.3, 0.6))`, `money -= round(money * frand(0.1, 0.3))` (при отрицательной казне долг только растёт), `anger += 15`, с вероятностью 10 % `king_hp = 0` («Король пал в бою»).
- Все числа — через `self.ask`, тексты — русские.

### `Say`/`Info`

- `Info(data, print_func=print)` вызывает `super().__init__(print_func)`; `treasury()`, `big_table()`, `small_table(money, resources)` — методы с `self`; весь вывод через `self.print`.
- `Say.erase_line()` остаётся; `Say.clear_screen()` использует `\x1b[2J\x1b[H` без печати разделителя (разделитель — только в `Info`); удаляется неиспользуемый `import os`.
- Прямые `print()`/`input()` в событиях запрещены; исключение — `debug.py`.

### Тестовая инфраструктура

- `events/__init__.py`, `tests/__init__.py` — **пустые**; импорты явные: `from events.caravan import Caravan`, `from events.event import Event`.
- `tests/test_caravan.py` переписать в unittest-сценарий с `ScriptedInput` и фиксированным рандомом (без `while True`).
- `tests/test_events.py` — тесты базового `Event` (chance, invoke, should_fire, debug с префиксом класса).
- `tests/fakes.py` + тесты на `Act`, `Data`, `Info`, `prices`, `Game`, каждое событие.
- `main.py`: `locale.setlocale` в `try/except locale.Error` с фолбэком, весь код — в `main()` под `if __name__ == "__main__":`; дубликат `debug()` удаляется, используется `from debug import debug`.

## What Goes Where

- **Implementation Steps** (`[ ]`): правки кода, тесты, документация в репозитории.
- **Post-Completion**: ручная проверка партии, проверка на другой машине (локаль), возможные будущие механики — без чекбоксов.

## Implementation Steps

### Task 1: Сделать тестовую инфраструктуру рабочей

**Files:**
- Create: `events/__init__.py` (пустой)
- Create: `tests/__init__.py` (пустой)
- Create: `tests/fakes.py`
- Modify: `main.py`, `tests/test_ask.py`
- Rewrite: `tests/test_events.py`, `tests/test_caravan.py`

- [ ] добавить пустые `events/__init__.py` и `tests/__init__.py`, перевести импорты событий на `from events.X import Y`
- [ ] удалить `sys.path.append('./events')` и `sys.path.append('..')`, поправить импорты в `main.py` и `tests/test_ask.py`
- [ ] написать `tests/fakes.py`: `ScriptedInput` (по исчерпании — `EOFError`), `SequenceRandom` (`random/rint/choice/gauss/randint`), `CaptureSay(*args, **kwargs)`
- [ ] переписать `tests/test_events.py` (устранить `IndentationError`) и `tests/test_caravan.py` (unittest-сценарий без бесконечного цикла, с `ScriptedInput`)
- [ ] проверить discovery: `python3 -m unittest discover -s tests -t . -v` — все тесты собираются и проходят (Caravan-тесты могут быть минимальными до Task 13)
- [ ] run tests — must pass before task 2

### Task 2: Расширить `Ask` (random, gauss, randint, corn, EOF, нормализация)

**Files:**
- Modify: `ask.py`
- Modify: `tests/test_ask.py`
- Create: `tests/test_ask_extra.py`

- [ ] добавить `random()`, `gauss(mu, sigma)`, `randint(min, max)` (inclusive) и инъекцию `random_func`/`gauss_func`/`randint_func`
- [ ] перенести нормализацию `strip().lower()` внутрь `Ask.read()`, ловить `EOFError` и выставлять `quit_requested`
- [ ] добавить `corn(max, prompt=..., try_once=False)`; EOF/пустой ввод → `[0, 0]`
- [ ] запретить отрицательные значения в `number()`, EOF → `(0, False, "")`
- [ ] убрать `@unittest.skip` у трёх тестов `corn`, обновить их под новый API
- [ ] написать тесты: `random`/`gauss`/`randint` с инъекцией (включая верхнюю границу `randint`), `corn` (успех, food > max, seed > остатка, мусор при `try_once`, EOF), отрицательный `number`, `quit_requested` при EOF, нормализация «  ДА  »
- [ ] run tests — must pass before task 3

### Task 3: Привести `Say`/`Info` к инжектируемому выводу

**Files:**
- Modify: `say.py`, `info.py`
- Create: `tests/test_info.py`, `tests/test_say.py`

- [ ] `Info(data, print_func=print)`, вызов `super().__init__`, весь вывод через `self.print`
- [ ] сделать `small_table(self, money, resources)` методом, исправить `treasury()`/`big_table()` (убрать прямые `print`)
- [ ] `Say.clear_screen()` — ANSI-очистка без печати разделителя; удалить `import os`
- [ ] написать тесты `Info` (treasury, big_table содержит все 5 ресурсов и казну, отрицательная казна, small_table) с `CaptureSay`, локаль `'C'`
- [ ] написать тесты `Say` (line/word/erase_line/clear_screen вызывают инжектированный print с ожидаемыми аргументами, включая `end=" "`)
- [ ] run tests — must pass before task 4

### Task 4: Вынести модель цен в `prices.py`

**Files:**
- Create: `prices.py`
- Modify: `stock.py` (демо-скрипт над `prices.Stock`)
- Create: `tests/test_prices.py`

- [ ] перенести `Stock` в `prices.py`, добавить инъекцию `random_func`/`randint_func`/`gauss_func` (`randint` inclusive)
- [ ] вынести `DEFAULT_LIMITS` в `prices.py` как единственный источник диапазонов и множителей
- [ ] `prices.py` не исполняет код при импорте; `stock.py` — 40-летнее демо под `if __name__ == "__main__"`, импортирующее `Stock`
- [ ] написать тесты `Stock`: `change` меняет цену в пределах `[min, max]`, `rise`/`fall` задают тренд, `keep` сбрасывает, детерминизм при фиксированных rng-функциях, `randint` включает `max`
- [ ] написать тест, что импорт `prices` и `stock` не печатает и не считает симуляцию
- [ ] run tests — must pass before task 5

### Task 5: Починить `Act` и стартовые данные

**Files:**
- Modify: `act.py`, `data.py`
- Create: `tests/test_act.py`, `tests/test_data.py`

- [ ] убрать неиспользуемые импорты и `shuffle_price`; `meet_new_year` — единственное место смены года
- [ ] `write_down_history`: `copy.deepcopy` цен, ресурсов, казны, недовольства, года (фикс алиасинга; история — задел на будущее, потребителей в этой итерации нет)
- [ ] `make_new_prices`: использовать `self.stocks` (`prices.Stock` с `ask.random`/`ask.randint`/`ask.gauss`), обновлять `data.prices`
- [ ] `Data.__init__`: удалить `probability`; `limits = copy.deepcopy(prices.DEFAULT_LIMITS)`; инициализировать `corn_for_food = peasant + soldier + 1` и `corn_for_seed = min(peasant, land)`; добавить `married`, `heir`; выровнять отступы
- [ ] написать тесты `Act`: ровно один год/дата/возраст за вызов, `king_hp-1`, `crop_rate` в диапазоне, цены в границах, история не меняется после следующего года (регресс на алиасинг), `embargo` — bool
- [ ] написать тесты `Data`: стартовые значения, отсутствие `probability`, `get()`, `limits` — копия и не мутирует `DEFAULT_LIMITS`, стартовые нормы зерна больше нуля
- [ ] run tests — must pass before task 6

### Task 6: Единый контракт `Event`

**Files:**
- Modify: `events/event.py`, `events/caravan.py`, `main.py`
- Modify: `tests/test_events.py`

- [ ] реализовать `Event.__init__(data, say, ask, info)`, `chance`, `should_fire()`, `invoke()` через `should_fire`, `start()` → `NotImplementedError`
- [ ] `Event.debug` — через `debug()` из `debug.py` (с префиксом класса)
- [ ] обновить `Caravan.__init__` под новый контракт (`chance = 100`) и передать `info` в `Caravan(...)` в `main.py`
- [ ] написать тесты: `invoke` не вызывает `start` при `dice=False`, вызывает при `True`; `should_fire` использует `chance`; `start` базового класса бросает `NotImplementedError`; `debug` выводит префикс класса (через capture stdout)
- [ ] run tests — must pass before task 7

### Task 7: Игровой цикл в `game.py` и импортируемый `main.py`

**Files:**
- Create: `game.py`
- Modify: `main.py`
- Create: `tests/test_game.py`

- [ ] реализовать `Game.play_year()` (один `meet_new_year`, таблица, события, вопрос о новом годе, бал при `money > 1000`) и `Game.play()` с остановкой по `quit_requested`
- [ ] реализовать `over()` (`king_hp <= 0` → смерть, `anger >= 100` → бунт), `next_king()` и обработку наследника в `play()`
- [ ] `main.py`: `build_events(data, say, ask, info)` — единственное место списка событий; `main()` собирает зависимости, локализует `locale` в `try/except locale.Error`, вызывает `Game(...)`, печатает причину; удалить дубликат `debug()`; весь код под `__main__`
- [ ] написать тесты: за один `play_year` год увеличивается ровно на 1; `build_events` возвращает события в заданном порядке (пока префикс из `Caravan`); `over()` для обоих условий; `king_hp <= 0` с `heir` → `next_king` и продолжение; EOF/`ScriptedInput` завершает `play()`, а не висит; `play()` возвращает причину
- [ ] run tests — must pass before task 8

### Task 8: Переписать `Vizier` (отчёт, недовольство, заговорщики, долг)

**Files:**
- Modify: `events/vizier.py`, `main.py`
- Create: `tests/test_vizier.py`

- [ ] перевести на instance-API и `super().__init__`, убрать несуществующие `check_rob_caravan`/`check_rob_church`, `chance = 100`
- [ ] исправить `check_population`: бегство считать после голода, клампить население в `>= 0`
- [ ] `check_army`: `allowance = min(rate, max(0, money))`, недоплата → дезертиры, отрицательная казна не обнуляется
- [ ] реализовать недовольство/заговорщиков по формулам выше; `check_vizier` — кража казны с шансом 5 %; расширить `report()` (жалованье, крысы, дезертиры, беглые, голод, рождения, недовольство, заговорщики, казна)
- [ ] включить `Vizier` в `build_events` и расширить тест порядка
- [ ] написать тесты: первый год с ненулевой нормой зерна без мора; голод/дезертиры/беглые уменьшают население и повышают `anger`; `anger` в `[0,100]`; `rebels` не больше населения; кража визиря; при `money < 0` долг сохраняется; отчёт содержит все строки; `chance == 100`
- [ ] run tests — must pass before task 9

### Task 9: Переписать `Distribute` (зерно)

**Files:**
- Modify: `events/distribute.py`, `main.py`
- Create: `tests/test_distribute.py`

- [ ] удалить посторонний метод `corn()` и глобальные импорты, использовать `self.ask.corn()`, `chance = 100`
- [ ] реализовать автоматическую раздачу (`min_for_food`, `min_for_seed`) и ручную; при нехватке зерна — пища в первую очередь, посев из остатка
- [ ] выставлять `data.corn_for_food`/`data.corn_for_seed`, списывать зерно, клампить `corn >= 0`
- [ ] включить `Distribute` в `build_events` и расширить тест порядка
- [ ] написать тесты: автораздача, ручная раздача, нехватка зерна (пища приоритетнее), зерно не уходит в минус, EOF в ручном вводе не падает, полный `Game.play_year()` с чистого `Data` не уничтожает население
- [ ] run tests — must pass before task 10

### Task 10: Переписать `Market` (маклер и ручная торговля)

**Files:**
- Modify: `events/market.py`, `main.py`
- Create: `tests/test_market.py`

- [ ] перевести на instance-API, `chance = 100`, `should_fire()` → `False` при `data.embargo`
- [ ] реализовать `broker()`: комиссия `round(money * frand(0.05, 0.2))`, случайный ресурс, покупка/продажа 5–20 % запаса по цене ±10 % от рыночной, проверка средств
- [ ] переписать `manual()`: `self.ask.input_func` вместо `input()`, явные `cost`/`income`, проверка ресурсов и денег, покупки только при `money > 0`, продажи при любой казне, применение всех сделок одним присваиванием
- [ ] `start()`: цикл «маклер / вручную / уйти» без `act`-глобалов, `info.big_table()` в конце
- [ ] включить `Market` в `build_events` и расширить тест порядка
- [ ] написать тесты: эмбарго блокирует торговлю; покупка уменьшает деньги и увеличивает ресурс; продажа наоборот и выводит казну из минуса; покупка при `money < 0` отклоняется; продажа больше запаса отклоняется; мусорный/пустой ввод возвращает к выбору; маклер списывает комиссию
- [ ] run tests — must pass before task 11

### Task 11: Переписать `Church`

**Files:**
- Modify: `events/church.py`, `main.py`
- Create: `tests/test_church.py`

- [ ] перевести на instance-API; `money`, `buildings`, `price` — атрибуты экземпляра; `should_fire()` → `False` при `money <= 0`, иначе `ask.dice(ask.rand(10, 50))`
- [ ] `info.treasury()`, `self.ask.number()` с диапазоном `0..money`, защита от `money == 0`
- [ ] снижать `anger` на 10 при щедром даре (> 40 %), повышать на 5 при жадном (< 20 %)
- [ ] `build()`: храм за `price` при `self.money >= self.price`, счётчик `buildings`, сообщение о постройке
- [ ] включить `Church` в `build_events` и расширить тест порядка
- [ ] написать тесты: `should_fire` при `money <= 0` → `False`; щедрый/средний/жадный дар меняют `anger`; деньги списываются; `money == 0` не делит на ноль; накопление и постройка храма ровно за `price`
- [ ] run tests — must pass before task 12

### Task 12: Переписать `Inheritance`

**Files:**
- Modify: `events/inheritance.py`, `main.py`
- Create: `tests/test_inheritance.py`

- [ ] перевести на instance-API, `self.info.small_table(money, resources)`, `chance = 10`
- [ ] заменить `random.uniform` на `self.ask.frand`, клампить отрицательные значения в 0
- [ ] включить `Inheritance` в `build_events` и расширить тест порядка
- [ ] написать тесты: наследство увеличивает казну и все 5 ресурсов; `small_table` вызван; значения неотрицательные; нулевое наследство не ломает игру; `chance == 10` (не срабатывает каждый год при `dice` → `False`)
- [ ] run tests — must pass before task 13

### Task 13: Починить `Caravan`

**Files:**
- Modify: `events/caravan.py`
- Modify: `tests/test_caravan.py`

- [ ] заменить формулу прибыли на `round(investment * frand(0.6, 1.4) * year)`
- [ ] защитить `rob()`: `investment >= 3` (плюс существующая проверка на вызове), отправка только при `money > 0`
- [ ] не отправлять/не грабить при некорректных суммах; `chance = 100` с внутренним `offer` 10 %
- [ ] написать тесты: отправка списывает деньги; при `money <= 0` отправки нет; возврат начисляет прибыль в границах 60–140 % × год; ограбление уменьшает инвестицию; `investment == 2` не падает; разграбление обнуляет; отказ не меняет деньги
- [ ] run tests — must pass before task 14

### Task 14: Новое событие `Marriage` и наследование престола

**Files:**
- Create: `events/marriage.py`
- Modify: `main.py`
- Create: `tests/test_marriage.py`

- [ ] реализовать событие по формулам раздела «Брак» (`chance = 15`, условия в `should_fire`, приданое, наследник)
- [ ] добавить событие в `build_events` и расширить тест порядка; добавить тест связки с `Game.next_king` (смерть с `heir` → игра продолжается)
- [ ] написать тесты: не срабатывает до 18 лет/при браке; согласие добавляет деньги и золото, ставит `married`; отказ повышает `anger`; наследник появляется при фиксированном рандоме; `next_king` сбрасывает HP/возраст и снижает `anger`
- [ ] run tests — must pass before task 15

### Task 15: Новое событие `War` и долг казны

**Files:**
- Create: `events/war.py`
- Modify: `main.py`, `events/vizier.py`, `events/market.py`
- Create: `tests/test_war.py`

- [ ] реализовать событие по формулам раздела «Война» (дань, бой, победа/поражение, возможная гибель короля), `chance = 10`, `should_fire()` при `year >= 3`
- [ ] уплата дани при `tribute > money` уводит казну в минус (без клампа) и повышает `anger`
- [ ] проверить и при необходимости поправить обработку отрицательной казны в `Vizier`/`Market` (долг не обнуляется, покупки запрещены)
- [ ] добавить событие в `build_events`, заменить тест порядка на полный список из 8 событий
- [ ] написать тесты: не срабатывает до 3-го года; уплата дани списывает деньги и повышает `anger`; дань больше казны → `money < 0`; продажа ресурса выводит казну в плюс; победа даёт золото/землю; поражение уменьшает армию/казну и повышает `anger`; гибель короля при фиксированном рандоме; отказ без армии не ломает игру
- [ ] run tests — must pass before task 16

### Task 16: Проверить критерии приёмки

**Files:**
- Modify: `docs/plans/20261209-restore-playable-game.md` (отметки)

- [ ] проверить, что все требования Overview реализованы: все 8 событий включены в `build_events`, цикл не удваивает год, проигрыш возможен, долг казны работает
- [ ] проверить края: `money == 0` и `money < 0`, отрицательный ввод, пустой ввод (EOF), `corn == 0`, армия == 0, `king_hp == 0` с наследником и без
- [ ] сценарный тест партии: игра заканчивается за 10–20 лет (допустимо 5–25), причина — `king_died`/`revolt`, после первого года население > 0
- [ ] прогнать полный набор: `python3 -m unittest discover -s tests -t . -v`
- [ ] smoke: `python3 main.py < /dev/null` без трейсбека, без `timeout`
- [ ] проверить запуск партии вручную (10+ лет, все события срабатывают)
- [ ] run tests — must pass before task 17

### Task 17: [Final] Обновить документацию

**Files:**
- Modify: `README.md`, `AGENTS.md`
- Move: `docs/plans/20261209-restore-playable-game.md` → `docs/plans/completed/`

- [ ] README: как играть, правила (цены, зерно, недовольство, война, брак, долг казны), запуск и тесты
- [ ] AGENTS.md: карта модулей (`game.py`, `prices.py`), контракт события 4 аргумента, `chance`/`should_fire` и таблица вероятностей, единственная команда discovery из корня, `Ask.quit_requested`/EOF-контракт, инъекция I/O и рандома, заметка про локаль
- [ ] перенести план в `docs/plans/completed/` (`mkdir -p docs/plans/completed`)
- [ ] run tests — final run, всё зелёное

## Post-Completion

**Ручная проверка**:
- полная партия 15–20 лет: брак, наследник, война, торги, церковь, караваны, голод и бунт, выход из долга после дани;
- проверка на машине без `ru_RU.utf-8` (Linux/CI): игра запускается с фолбэком локали, числа без группировки;
- проверка вывода `info.big_table()` при больших числах и отрицательной казне — колонки не разъезжаются.

**Внешние системы**:
- внешних потребителей и деплоя нет; при появлении CI — добавить шаг `python3 -m unittest discover -s tests -t . -v`.
- возможные будущие задачи (не входят в план): эпидемия чумы, заговорщики как отдельное событие, налоги, урожайность по земле, сохранение/загрузка партии, отображение истории в отчёте.
