# Восстановление играбельной «Эйфории»

## Overview

Цель — привести репозиторий к состоянию, в котором `python3 main.py` запускает полноценную партию: работают все шесть уже написанных событий (`Caravan`, `Vizier`, `Market`, `Distribute`, `Church`, `Inheritance`), добавлены два задуманных (`Marriage`, `War`), игровой цикл корректно считает годы и умеет заканчиваться, а всё поведение покрыто тестами.

Проблема: после перехода с модульных глобальных переменных на инъекцию зависимостей (`Say` → `Ask` → `Data` → `Info` → `Act`) события не были переписаны. Четыре из шести (`Market`, `Distribute`, `Church`, `Inheritance`) ссылаются на несуществующие модульные глобалы (`data`, `say`, `ask`, `act`) и падают при первом же срабатывании; `Vizier` сломан иначе (нет `super().__init__`, вызывает несуществующие `check_rob_caravan`/`check_rob_church`, `check_vizier`/`rebels` — заглушки); `Caravan` работает. Поэтому в `main.py` включён только `Caravan`. Дополнительно есть ошибки в игровом цикле (двойной год), в истории цен (алиасинг словаря), в `Info` (методы без `self`), а тестовая инфраструктура частично неработоспособна.

Результат: единый контракт события, тестируемый игровой цикл, детерминированные экономические модели (цены, недовольство, война) с инъекцией ввода и рандома, зелёный набор тестов, запускаемый одной командой.

## Context (from discovery)

- **Модули**: `main.py` (единственный вход), `say.py`, `ask.py`, `data.py`, `info.py`, `act.py`, `debug.py`; события в `events/` (`event.py`, `caravan.py`, `market.py`, `distribute.py`, `vizier.py`, `church.py`, `inheritance.py`); тесты в `tests/` (`test_ask.py`, `test_events.py`, `test_caravan.py`); `stock.py` — отдельный эксперимент с моделью цен, выполняется при импорте.
- **Рабочий контракт**: `Say(print_func)` → `Ask(say, input_func, random_int_func, random_float_func, random_choice_func)` → `Data(ask)` → `Info(data)` → `Act(data, ask)`; события создаются как `Event(data, say, ask)` и вызываются из списка `events` в `main.py`.
- **Соглашения**: UI/комментарии/коммиты по-русски; `ask.rand(min, max)` — `randrange`, `max` эксклюзивный; `ask.dice(p)` — проценты; `ask.number()` возвращает `(value, error, msg)`, а `-1` — и при ошибке парсинга, и при отрицательном вводе (различаются только `msg`, вызывающие проверяют `error`); `{:n}` требует `ru_RU.utf-8`, лока ставится только в `main.py`.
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
| `tests/test_ask.py` | 3 теста `corn` в `@skip`, тестируют несуществующий `Ask.corn`; discovery из корня блокируют не `sys.path.append('..')`, а `IndentationError` в `test_events.py` и бесконечный цикл `test_caravan.py` |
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
- **fakes**: `tests/fakes.py` — `ScriptedInput(*answers)` (очередь ответов; исчерпание — `EOFError`, чтобы проверять EOF-политику), `SequenceRandom` с `random()/rint()/choice()/gauss()/randint()` для всех инжектируемых функций, `CapturePrint` (запись аргументов переданной функции печати). `SequenceRandom` хранит отдельные очереди по методам (`random`/`rint`/`choice`/`gauss`/`randint`), поэтому порядок вызовов между событиями не влияет на сценарий; исчерпание очереди и неиспользованные значения в конце теста считаются ошибкой. **Все fakes принимают `(*args, **kwargs)`**: `Say.word` вызывает `self.print(end=" ", *args)`.
- **вероятности в тестах**: `ask.dice(100)` использует `random_int_func(100) < 100`, поэтому инжектированный `rint` для гарантированного срабатывания должен возвращать значения `[0, 99]`; `100` и больше дают `False`.
- **нормализация ввода**: выполняется внутри `Ask` (Task 2), поэтому `ScriptedInput` отдаёт «сырые» строки без `strip().lower()`.
- **локали**: тесты не должны зависеть от `ru_RU.utf-8`. `Info`-тесты сохраняют текущую локаль, форсируют `'C'` в `setUp` и восстанавливают именно сохранённую локаль в `tearDown` (не хардкодить `ru_RU.utf-8`); числа в ассертах сравнивать той же локалью или подстроками. Fallback локали в `main()` тестами `Info` не проверяется: он покрывается smoke-запуском на машине без `ru_RU.utf-8` (Post-Completion).
- **e2e**: UI-based e2e в проекте нет. Вместо них — сценарные тесты `python3 -m unittest` на полный год `Game.play_year()` и на партию с скриптованным вводом. Сценарный тест партии задаёт сценарий явно: полная последовательность ответов `ScriptedInput` и `SequenceRandom` с очередями по методам; тест ассертит точный год и причину и должен падать при изменении сценария, а не подстраиваться.
- **smoke** (после каждой задачи): `python3 main.py < /dev/null` должен завершаться штатно — без `timeout` (на macOS его нет) и без трейсбека; EOF трактуется как выход из партии (см. EOF-контракт).

## Progress Tracking

- отмечать выполненное `[x]` сразу по завершении
- новые найденные задачи помечать ➕
- блокеры/отклонения помечать ⚠️
- при изменении объёма обновлять план
- держать план в синхронизации с фактической работой

## Solution Overview

Выбран поэтапный путь (вариант A): сначала инфраструктура и общий каркас, затем события по одному, затем экономика, новые события и документация. Каждый шаг оставляет игру запускаемой.

Ключевые решения:

1. **Структура остаётся плоской**, но упорядоченной: модули в корне, `events/` и `tests/` становятся обычными пакетами (`__init__.py` **пустые**), импорты — явные: `from events.caravan import Caravan`. Это убирает `sys.path.append('./events')`; discovery из корня становится возможным после починки `test_events.py` (`IndentationError`) и `test_caravan.py` (бесконечный цикл) в Task 1. Новый модуль `prices.py` — в корне.
2. **Единый контракт события**: `Event(data, say, ask, info)`, атрибут `chance` (проценты) и/или переопределённый `should_fire()`, `invoke()` вызывает `start()` только если событие сработало. `Data.probability` удаляется; вероятности задаются таблицей ниже. `main.py` получает `build_events(...)` — единственное место, где перечислены включённые события.
3. **Игровой цикл вынесен в `game.py`** (`Game`), а `main.py` только собирает зависимости, вызывает `build_events`/`Game.play()` и печатает причину окончания. Весь исполняемый код `main.py` — под `if __name__ == "__main__":`, чтобы `build_events` импортировался тестом.
4. **Экономика детерминируема**: `prices.DEFAULT_LIMITS` — единственный источник диапазонов; `Data.limits` — его копия; `Data` инициализирует стартовые `prices` из `limits`, `Act` владеет экземплярами `Stock` и после создания синхронизирует и обновляет `data.prices`. `Ask` получает `random()`, `gauss()`, `randint()` (inclusive) для инъекции.
5. **Недовольство и бунт** считаются в `Vizier` по исходам года; `Game.over()` первым проверяет бунт (`anger >= 100`), затем смерть короля. Наследник продлевает только партию, закончившуюся смертью короля, но не отменяет бунт. `rebels` — информационный показатель в отчёте, механического эффекта у него нет. Гнев растёт пропорционально тяжести голода, типичная партия — 10–20 лет (ориентир для ручной проверки, сценарный тест при фиксированном рандоме ассертит точный год и причину).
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
| `Marriage` | `should_fire()` → `False` при `king_age < 18`; если `married` и наследника ещё нет — срабатывает ежегодно и внутри `start()` с вероятностью 25 % ставит `heir = True`; если ещё не женат — свадебный бросок `chance = 15`; если женат и наследник уже есть — `False` |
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

- **порядок на год**: `act.meet_new_year()` (ровно один раз) → `info.big_table()` → события в порядке `build_events` → вопрос «Встречаете новый год?» (`ask.yesno(default=True)`) → новогодний бал (если `money > 1000`). `over()` проверяется после `act.meet_new_year()` (там уменьшается `king_hp`) и после событий года, до вопроса «Встречаете новый год?» и бала: при непустой причине остаток года не выполняется, а `play()` обрабатывает наследника (`next_king()` только для `"king_died"`) или завершает партию. EOF завершает партию через флаг `quit_requested`; пустой ответ (просто Enter) даёт `default=True`, то есть игра продолжается.
- **порядок событий**: `Vizier` (отчёт и расчёты за прошлый год) → `Distribute` (норма зерна на новый год) → `Market` → `Caravan` → `Church` → `Inheritance` → `Marriage` → `War`. `Distribute` стоит после `Vizier`, потому что `Vizier` отчитывается за уже израсходованное зерно, а `Distribute` выделяет норму на год наступающий. Порядок фиксируется в `build_events()` и проверяется тестом. Каждая задача вставляет своё событие сразу на это место, а тест порядка проверяет относительный порядок уже включённых событий (полный список из 8 — в Task 15).
- **границы года для зерна**: `Vizier` отчитывается за завершившийся год и читает `corn_for_food`/`corn_for_seed`, назначенные `Distribute` в прошлом году, и `crop_rate`, рассчитанный `meet_new_year()` в начале текущего года как урожайность завершившегося года (`harvest = corn_for_seed * crop_rate` добавляется к амбару до раздачи). `Distribute` затем назначает нормы наступающего года и списывает их из амбара, `crop_rate` не читает и не меняет. Стартовые нормы из `Data.__init__` описывают нулевой год.
- **EOF/выход**: `Ask.read()` при `EOFError` выставляет `self.quit_requested = True` и возвращает `""`; `Game.play()` и `play_year()` останавливаются, как только флаг поднят, а циклы событий (`Market.start()`, `broker()`, `manual()`) обязаны проверять флаг и завершать событие, а не задавать следующий вопрос. Это гарантирует завершение по `python3 main.py < /dev/null` и выход из любых `while error:`-циклов.
- **`over()` и наследник**: `over()` проверяет бунт первым: `anger >= 100` → `"revolt"`, иначе `king_hp <= 0` → `"king_died"`. `play()` продлевает игру только при `"king_died"` и `data.heir`: вызывает `next_king()`, сбрасывает причину и продолжает. Бунт приоритетен и наследником не отменяется; при одновременных условиях (`anger >= 100` и `king_hp <= 0`) возвращается `"revolt"`. Без наследника игра заканчивается.
- **`next_king()`**: `king_age = 16`, `king_hp = 10`, `married = False`, `heir = False`, `anger = max(0, anger - 30)`, сообщение «На престол взошёл наследник!». Сброс `married`/`heir` обязателен, иначе новый король не сможет снова жениться и завести наследника.
- **окончание**: `play()` возвращает причину (`"king_died"`/`"revolt"`/`None`), `main()` печатает финальное сообщение и год правления.

### Модель цен (`prices.py`)

- `DEFAULT_LIMITS = {'gold': (800, 2000, 0.1), 'land': (80, 160, 1.0), 'corn': (4, 20, 10.0), 'peasant': (50, 200, 1.0), 'soldier': (100, 300, 0.5)}` — единственный источник диапазонов.
- `Data.limits = copy.deepcopy(prices.DEFAULT_LIMITS)`; `info.big_table()` продолжает читать `data.limits[name][2]` как множитель курса.
- `Stock(min, max, random_func=random.random, randint_func=random.randint, gauss_func=random.gauss)`:
  - `change()`: с вероятностью 0.2 меняет тренд; `delta = round(|gauss(median, 0.333)| * trend * range)`; `price = min(max(price + delta, min), max)` — явный клампинг к `[min, max]` (без отскока `max - randint(...)`/`min + randint(...)`; тренд при клампинге не разворачивается, его меняет только бросок 0.2); затем сбрасывает `median`/`chance`;
  - `rise(percent)`/`fall(percent)` — резкий тренд перед `change()`;
  - `randint_func` **включает** верхнюю границу (`random.randint`), в отличие от `ask.rand`.
- `Act.__init__` создаёт `self.stocks` из `data.limits` с `ask.random`/`ask.randint`/`ask.gauss` и синхронизирует `data.prices = {name: stock.price}`; `Data.__init__` инициализирует `prices` из `limits` через `ask.rand` (нужно `Info`, который может работать без `Act`), а после создания `Act` единственным источником истины становятся `stocks`. `make_new_prices()` вызывает `change()` и пишет `data.prices`.
- `prices.py` — библиотека без исполнения при импорте; `stock.py` остаётся демо-скриптом (`from prices import Stock`, 40-летняя симуляция под `if __name__ == "__main__"`).

### `Ask` — дополнения и EOF

- `random()` → `random_func` (по умолчанию `random.random`);
- `gauss(mu, sigma)` → `gauss_func` (по умолчанию `random.gauss`);
- `randint(min, max)` → `randint_func` (по умолчанию `random.randint`, **включая** `max`);
- `read()` — единственная точка ввода: делает `strip().lower()`, при `EOFError` выставляет `quit_requested = True` и возвращает пустую строку `""` (от этого контракта зависят `yesno`, `number` и `corn`); дефолтный `input_func` — `lambda: input()` без `strip().lower()`, нормализация больше не дублируется в фейках;
- `number(prompt, max, error_msg=...)`: отрицательные → `(-1, True, "Число не может быть отрицательным!")`; при `max <= 0` печатает «В казне нет денег!» через `self.say` и сразу возвращает `(0, False, "")` — `error=False` обязателен, иначе `while error:` у вызывающих закрутится вечно; EOF → `(0, False, "")`, чтобы `while error:` завершался; `-1` возвращается и при ошибке парсинга, и при отрицательном вводе — различаются только `msg`, поэтому вызывающие проверяют `error`, а не значение;
- `corn(max, prompt="Сколько тонн зерна на еду, сколько на посев?", try_once=False)`: парсит два числа, клипует `seed` под остаток, возвращает `[food, seed]`; EOF/пустой ввод → `[0, 0]`; мусор при `try_once` → `[-1, -1]`. Восстанавливает 3 пропущенных теста.
- `yesno` при EOF возвращает `default`; выход из игры обрабатывается через `quit_requested` в `Game` и в циклах событий (`Market`), а не через семантику `yesno`.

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
rebels = min(peasant_after, round(peasant_after * anger / 100))  # только для отчёта
```

Дополнительно: `Church` при щедром даре (> 40 %) снижает `anger` на 10, при жадном (< 20 %) повышает на 5; `Marriage` снижает на 10 (отказ +5); проигранная война +15; уплаченная дань +5.

`rebels` — информационный показатель в отчёте визиря: механического эффекта в этой итерации нет, бунт определяется `anger >= 100`. `Game.over()`: сначала `anger >= 100` → `"revolt"`, затем `king_hp <= 0` → `"king_died"`. При фиксированном рандоме партия детерминирована: сценарный тест ассертит точную причину и год, а диапазон 10–20 лет остаётся ориентиром только для ручной проверки. Смерть короля без наследника — штатное окончание; брак и наследник продлевают игру (после `next_king()` сброс `married` позволяет новому королю снова жениться); бунт возможен при хроническом голоде.

### Долг казны

`data.money` может быть отрицательным — это осознанный долг (например, выплаченная дань):

- `Vizier.check_army`: ставка `soldiers * 10`; выплата `allowance = min(rate, max(0, money))`; недоплата считается от полной ставки → дезертиры; при отрицательной казне `allowance = 0`, и `money` **не обнуляется** (регресс на текущее `money -= money`);
- `Market`: покупки запрещены при `money <= 0` и при `cost > money`; продажи разрешены всегда и выводят казну из минуса; комиссия маклера считается от `max(0, money)`;
- `Church`: `should_fire()` → `False` при `money <= 0`;
- `Caravan`: отправка только при `money > 0`;
- `Inheritance`, `Marriage` (приданое), победа в войне, выплата каравана — источники восстановления бюджета;
- `info.big_table()`/`treasury()` показывают отрицательную казну как есть.

Тесты обязательны: дань больше казны → `money < 0`; `Vizier` не обнуляет долг; продажа ресурса выводит казну в плюс; при отрицательной казне `Market` не даёт покупать, `Church`/`Caravan` не запускаются. Регресс-тесты долга для `Vizier` — в Task 8, для `Market` — в Task 10; Task 15 только принимает работу.

### Брак (`Marriage`)

- `should_fire()` → `False` при `king_age < 18`.
- Если `data.married` и наследника ещё нет — событие срабатывает ежегодно, и внутри `start()` с вероятностью 25 % ставит `heir = True` («Родился наследник!»); приданое в этом случае не выдаётся.
- Если король ещё не женат — обычный свадебный бросок `chance = 15`; согласие даёт приданое `money += rand(500, 3000)`, `gold += rand(5, 50)`, `married = True`, `anger -= 10`.
- Если женат и наследник уже есть — событие не срабатывает (`should_fire()` → `False`).
- Отказ: `anger += 5`.
- Наследник расходуется `Game.next_king()` при смерти короля. `next_king()` сбрасывает `married`/`heir`, поэтому новый король снова проходит свадебный бросок и может завести нового наследника.

### Война (`War`)

- `chance = 10`, `should_fire()` → `False` при `data.year < 3`.
- Посол требует дань `tribute = round(max(0, money) * 0.3) + 1000`.
- Уплата разрешена **всегда**, даже если `tribute > money` → `money -= tribute` (долг), `anger += 5`.
- Отказ: бой. `strength = soldiers * 2 + max(0, money) // 100`; `enemy = rand(100, 100 + year * 25)`.
  - победа (`strength >= enemy`): `gold += rand(10, 60)`, `land += rand(10, 50)`, `anger -= 5`;
  - поражение: `soldiers -= round(soldiers * frand(0.3, 0.6))`, `money -= round(abs(money) * frand(0.1, 0.3))` (долг растёт по модулю и при отрицательной казне), `anger += 15`, с вероятностью 10 % `king_hp = 0` («Король пал в бою»).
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
- [ ] написать `tests/fakes.py`: `ScriptedInput` (по исчерпании — `EOFError`), `SequenceRandom` (`random/rint/choice/gauss/randint`; отдельные очереди по методам, исчерпание очереди и неиспользованные значения в конце теста — ошибка), `CapturePrint(*args, **kwargs)`
- [ ] в `tests/test_events.py` устранить `IndentationError` и оставить smoke-тест текущего поведения (`Caravan` создаётся по старому контракту, `invoke()` вызывает `start()`); тесты контракта `Event` (`chance`/`should_fire`/`invoke`) появятся в Task 6, когда контракт будет реализован
- [ ] переписать `tests/test_caravan.py` в unittest-сценарий без бесконечного `while True`, с `ScriptedInput`
- [ ] проверить discovery: `python3 -m unittest discover -s tests -t . -v` — все тесты собираются и проходят (Caravan-тесты могут быть минимальными до Task 13)
- [ ] run tests — must pass before task 2

### Task 2: Расширить `Ask` (random, gauss, randint, corn, EOF, нормализация)

**Files:**
- Modify: `ask.py`
- Modify: `tests/test_ask.py`
- Create: `tests/test_ask_extra.py`

- [ ] добавить `random()`, `gauss(mu, sigma)`, `randint(min, max)` (inclusive) и инъекцию `random_func`/`gauss_func`/`randint_func`
- [ ] ввести `read()` как единственную точку ввода: перенести туда нормализацию `strip().lower()`, при `EOFError` выставлять `quit_requested = True` и возвращать `""`; дефолтный `input_func` становится `lambda: input()` без `strip().lower()`
- [ ] добавить `corn(max, prompt=..., try_once=False)`; EOF/пустой ввод → `[0, 0]`
- [ ] запретить отрицательные значения в `number()`, при `max <= 0` напечатать «В казне нет денег!» через `self.say` и сразу вернуть `(0, False, "")` (именно `error=False`, иначе `while error:` не завершится), EOF → `(0, False, "")`; задокументировать, что `-1` означает и ошибку парсинга, и отрицательный ввод (различаются только `msg`)
- [ ] убрать `@unittest.skip` у трёх тестов `corn`, обновить их под новый API
- [ ] написать тесты: `random`/`gauss`/`randint` с инъекцией (включая верхнюю границу `randint`), `corn` (успех, food > max, seed > остатка, мусор при `try_once`, EOF), отрицательный `number`, `number` при `max <= 0` возвращает `error=False` и `while error:` завершается без списания денег, `read()` при EOF возвращает `""` и поднимает `quit_requested`, EOF в `yesno`/`number`/`corn` не падает, нормализация «  ДА  »
- [ ] run tests — must pass before task 3

### Task 3: Привести `Say`/`Info` к инжектируемому выводу

**Files:**
- Modify: `say.py`, `info.py`
- Create: `tests/test_info.py`, `tests/test_say.py`

- [ ] `Info(data, print_func=print)`, вызов `super().__init__`, весь вывод через `self.print`
- [ ] сделать `small_table(self, money, resources)` методом, исправить `treasury()`/`big_table()` (убрать прямые `print`)
- [ ] `Say.clear_screen()` — ANSI-очистка без печати разделителя; удалить `import os`
- [ ] написать тесты `Info` (treasury, big_table содержит все 5 ресурсов и казну, отрицательная казна, small_table) с `CapturePrint`; в `setUp` форсировать локаль `'C'`, в `tearDown` восстановить сохранённую локаль (не хардкодить `ru_RU.utf-8`); fallback локали в `main()` этими тестами не проверяется
- [ ] написать тесты `Say` (line/word/erase_line/clear_screen вызывают инжектированный print с ожидаемыми аргументами, включая `end=" "`)
- [ ] run tests — must pass before task 4

### Task 4: Вынести модель цен в `prices.py`

**Files:**
- Create: `prices.py`
- Modify: `stock.py` (демо-скрипт над `prices.Stock`)
- Create: `tests/test_prices.py`

- [ ] перенести `Stock` в `prices.py`, добавить инъекцию `random_func`/`randint_func`/`gauss_func` (`randint` inclusive)
- [ ] `change()` клампит цену: `price = min(max(price + delta, min), max)` (отскок `max - randint(...)`/`min + randint(...)` убирается, тренд при клампинге не разворачивается), после чего сбрасывает `median`/`chance`
- [ ] вынести `DEFAULT_LIMITS` в `prices.py` как единственный источник диапазонов и множителей
- [ ] `prices.py` не исполняет код при импорте; `stock.py` — 40-летнее демо под `if __name__ == "__main__"`, импортирующее `Stock`
- [ ] написать тесты `Stock`: `change` меняет цену в пределах `[min, max]` и ровно клампится к `min`/`max` при выходе за границу, `rise`/`fall` задают тренд, `keep` сбрасывает, детерминизм при фиксированных rng-функциях, `randint` включает `max`
- [ ] написать тест, что импорт `prices` и `stock` не печатает и не считает симуляцию
- [ ] run tests — must pass before task 5

### Task 5: Починить `Act` и стартовые данные

**Files:**
- Modify: `act.py`, `data.py`
- Create: `tests/test_act.py`, `tests/test_data.py`

- [ ] убрать неиспользуемые импорты и `shuffle_price`; `meet_new_year` — единственное место смены года
- [ ] `write_down_history`: `copy.deepcopy` цен, ресурсов, казны, недовольства, года (фикс алиасинга; история — задел на будущее, потребителей в этой итерации нет)
- [ ] `Act.__init__` создаёт `self.stocks` (`prices.Stock` с `ask.random`/`ask.randint`/`ask.gauss`) и синхронизирует `data.prices = {name: stock.price}` — после создания `Act` цены берутся только из `stocks`; `make_new_prices()` обновляет их через `change()`
- [ ] `Data.__init__`: удалить `probability`; `limits = copy.deepcopy(prices.DEFAULT_LIMITS)`; инициализировать `prices` из `limits` через `ask.rand` (как раньше — `Info` должен работать без `Act`, это важно для `tests/test_info.py`); инициализировать `corn_for_food = peasant + soldier + 1` и `corn_for_seed = min(peasant, land)`; добавить `married`, `heir`; выровнять отступы
- [ ] ⚠️ после удаления `probability` модули `market.py`/`church.py` падают при импорте, пока их не перепишут в Task 10/11: до этого их нельзя импортировать, в том числе в тестах
- [ ] написать тесты `Act`: ровно один год/дата/возраст за вызов, `king_hp-1`, `crop_rate` в диапазоне, цены в границах и совпадают с `stocks`, история не меняется после следующего года (регресс на алиасинг), `embargo` — bool
- [ ] написать тесты `Data`: стартовые значения, отсутствие `probability`, `get()`, `limits` — копия и не мутирует `DEFAULT_LIMITS`, стартовые `prices` для всех 5 ресурсов в пределах `limits` (Data работает без Act), стартовые нормы зерна больше нуля
- [ ] run tests — must pass before task 6

### Task 6: Единый контракт `Event`

**Files:**
- Modify: `events/event.py`, `events/caravan.py`, `main.py`
- Modify: `tests/test_events.py`

- [ ] реализовать `Event.__init__(data, say, ask, info)`, `chance`, `should_fire()`, `invoke()` через `should_fire`, `start()` → `NotImplementedError`
- [ ] `Event.debug` — через `debug()` из `debug.py` (с префиксом класса)
- [ ] обновить `Caravan.__init__` под новый контракт (`chance = 100`) и передать `info` в `Caravan(...)` в `main.py` (по финальному порядку `Caravan` занимает четвёртое место, после `Market`)
- [ ] написать тесты контракта `Event` (перенесённые из Task 1 после реализации контракта): `invoke` не вызывает `start` при `dice=False`, вызывает при `True`; `should_fire` использует `chance`; при `chance = 100` инжектированный `rint` возвращает `[0, 99]`; `start` базового класса бросает `NotImplementedError`; `debug` выводит префикс класса (через capture stdout)
- [ ] run tests — must pass before task 7

### Task 7: Игровой цикл в `game.py` и импортируемый `main.py`

**Files:**
- Create: `game.py`
- Modify: `main.py`
- Create: `tests/test_game.py`

- [ ] реализовать `Game.play_year()` (один `meet_new_year`, таблица, события, вопрос о новом годе, бал при `money > 1000`) и `Game.play()` с остановкой по `quit_requested`
- [ ] реализовать `over()`: сначала `anger >= 100` → `"revolt"`, иначе `king_hp <= 0` → `"king_died"`; `next_king()` сбрасывает `king_age = 16`, `king_hp = 10`, `married = False`, `heir = False`, `anger = max(0, anger - 30)`; обработать наследника в `play()` только для причины `"king_died"`
- [ ] `main.py`: `build_events(data, say, ask, info)` — единственное место списка событий; `main()` собирает зависимости, локализует `locale` в `try/except locale.Error`, вызывает `Game(...)`, печатает причину; удалить дубликат `debug()`; весь код под `__main__`
- [ ] написать тесты: за один `play_year` год увеличивается ровно на 1; `build_events` возвращает события в заданном относительном порядке (на этом шаге — `[Caravan]`, в Task 15 — полный список); `over()` для каждого условия; при одновременных `anger >= 100` и `king_hp <= 0` возвращается `"revolt"`; бунт с `heir` не продлевает игру; `king_hp <= 0` с `heir` → `next_king` и продолжение, `married`/`heir` сброшены; пустой ответ (Enter) на «Встречаете новый год?» продолжает партию, EOF/`ScriptedInput` завершает `play()`, а не висит; `play()` возвращает причину; `over()` после `meet_new_year`/событий прерывает остаток года (нет вопроса о новом годе и бала), а с наследником `play()` вызывает `next_king()` и продолжает партию
- [ ] run tests — must pass before task 8

### Task 8: Переписать `Vizier` (отчёт, недовольство, заговорщики, долг)

**Files:**
- Modify: `events/vizier.py`, `main.py`
- Create: `tests/test_vizier.py`

- [ ] перевести на instance-API и `super().__init__`, убрать несуществующие `check_rob_caravan`/`check_rob_church`, `chance = 100`
- [ ] исправить `check_population`: бегство считать после голода, клампить население в `>= 0`
- [ ] `check_crop`: после расчёта `rats_eat` вычитать его из `resources['corn']` (крысы реально уменьшают запас), не уводить зерно в минус
- [ ] `check_army`: `allowance = min(rate, max(0, money))`, недоплата → дезертиры, отрицательная казна не обнуляется
- [ ] реализовать недовольство/заговорщиков по формулам выше; `check_vizier` — кража `stolen = round(max(0, money) * frand(0.05, 0.2))` при срабатывании (5 %); расширить `report()` (жалованье, крысы, дезертиры, беглые, голод, рождения, недовольство, заговорщики, казна)
- [ ] включить `Vizier` в `build_events` на первое место и расширить тест порядка
- [ ] написать тесты: первый год с ненулевой нормой зерна без мора; голод/дезертиры/беглые уменьшают население и повышают `anger`; крысы уменьшают запас зерна; `anger` в `[0,100]`; `rebels` не больше населения и не влияет на проигрыш; кража визиря уменьшает казну и не уходит в минус при `money <= 0`; при `money < 0` долг сохраняется после жалованья (регресс-тест долга); урожай считается от нормы прошлого года и `crop_rate`; `Distribute` не меняет значения, которые прочитал `Vizier`; отчёт содержит все строки; `chance == 100`
- [ ] run tests — must pass before task 9

### Task 9: Переписать `Distribute` (зерно)

**Files:**
- Modify: `events/distribute.py`, `main.py`
- Create: `tests/test_distribute.py`

- [ ] удалить посторонний метод `corn()` и глобальные импорты, использовать `self.ask.corn()`, `chance = 100`
- [ ] реализовать автоматическую раздачу (`min_for_food`, `min_for_seed`) и ручную; при нехватке зерна — пища в первую очередь, посев из остатка
- [ ] фолбэк при EOF/`quit_requested` в ручном вводе: `ask.corn` вернёт `[0, 0]`, поэтому не оставлять норму нулевой — применить автоматическую норму (`min_for_food`/`min_for_seed`), урезанную под доступное зерно (сначала еда, посев из остатка), чтобы на следующий год `Vizier` не заморил население
- [ ] выставлять `data.corn_for_food`/`data.corn_for_seed`, списывать зерно, клампить `corn >= 0`
- [ ] включить `Distribute` в `build_events` на второе место (после `Vizier`) и расширить тест порядка
- [ ] написать тесты: автораздача, ручная раздача, нехватка зерна (пища приоритетнее), зерно не уходит в минус, EOF в ручном вводе не падает и не оставляет нулевую норму, двухлетний регресс-тест «после EOF население не вымирает», полный `Game.play_year()` с чистого `Data` не уничтожает население; `Distribute` не читает и не меняет `crop_rate`; назначенная норма равна той, которую `Vizier` прочитает в следующем году
- [ ] run tests — must pass before task 10

### Task 10: Переписать `Market` (маклер и ручная торговля)

**Files:**
- Modify: `events/market.py`, `main.py`
- Create: `tests/test_market.py`

- [ ] перевести на instance-API, `chance = 100`, `should_fire()` → `False` при `data.embargo`
- [ ] реализовать `broker()`: в начале явно проверить `ask.quit_requested` и вернуть завершение; комиссия `round(max(0, money) * frand(0.05, 0.2))` (при отрицательной казне — 0, а не доплата игроку), случайный ресурс, покупка/продажа 5–20 % запаса по цене ±10 % от рыночной, проверка средств. Контракт: возвращает `True`, если сделка совершена или событие завершено (включая `quit_requested`), `False` — если сделка не состоялась и нужно вернуться к меню; цикл использует `complete = self.broker()`
- [ ] переписать `manual()`: читать через `self.ask.read()` (публичный метод, а не `ask.input_func`, иначе обходятся нормализация и обработка EOF), явные `cost`/`income`, проверка ресурсов и денег, покупки только при `money > 0`, продажи при любой казне, применение всех сделок одним присваиванием. Контракт возврата — как у `broker()`
- [ ] `start()`: цикл «маклер / вручную / уйти» без `act`-глобалов; в начале каждой итерации и после каждого вопроса проверять `ask.quit_requested` и завершать событие (любой повторный вопрос после EOF не должен крутиться вечно); `info.big_table()` в конце
- [ ] включить `Market` в `build_events` на третье место (после `Distribute`) и расширить тест порядка
- [ ] написать тесты: эмбарго блокирует торговлю; покупка уменьшает деньги и увеличивает ресурс; продажа наоборот и выводит казну из минуса (регресс-тест долга); покупка при `money < 0` отклоняется; продажа больше запаса отклоняется; мусорный/пустой ввод возвращает к выбору; маклер списывает комиссию при положительной казне и не доплачивает при отрицательной; EOF в меню, `broker()` и `manual()` завершает событие, а не зацикливается
- [ ] run tests — must pass before task 11

### Task 11: Переписать `Church`

**Files:**
- Modify: `events/church.py`, `main.py`
- Create: `tests/test_church.py`

- [ ] перевести на instance-API; `money`, `buildings`, `price` — атрибуты экземпляра; `should_fire()` → `False` при `money <= 0`, иначе `ask.dice(ask.rand(10, 50))`
- [ ] `info.treasury()`, `self.ask.number()` с диапазоном `0..money`, защита от `money == 0`
- [ ] снижать `anger` на 10 при щедром даре (> 40 %), повышать на 5 при жадном (< 20 %)
- [ ] `build()`: храм за `price` при `self.money >= self.price`, счётчик `buildings`, сообщение о постройке
- [ ] включить `Church` в `build_events` на пятое место (после `Caravan`) и расширить тест порядка
- [ ] написать тесты: `should_fire` при `money <= 0` → `False`; щедрый/средний/жадный дар меняют `anger`; деньги списываются; `money == 0` не делит на ноль; накопление и постройка храма ровно за `price`
- [ ] run tests — must pass before task 12

### Task 12: Переписать `Inheritance`

**Files:**
- Modify: `events/inheritance.py`, `main.py`
- Create: `tests/test_inheritance.py`

- [ ] перевести на instance-API, `self.info.small_table(money, resources)`, `chance = 10`
- [ ] заменить `random.uniform` на `self.ask.frand`, клампить отрицательные значения в 0
- [ ] включить `Inheritance` в `build_events` на шестое место (после `Church`) и расширить тест порядка
- [ ] написать тесты: наследство увеличивает казну и все 5 ресурсов; `small_table` вызван; значения неотрицательные; нулевое наследство не ломает игру; `chance == 10` (не срабатывает каждый год при `dice` → `False`)
- [ ] run tests — must pass before task 13

### Task 13: Починить `Caravan`

**Files:**
- Modify: `events/caravan.py`
- Modify: `tests/test_caravan.py`

- [ ] заменить формулу прибыли на выплату `payout = round(investment * frand(0.6, 1.4) * year)`; вложение **не возвращается**, поэтому при `year == 1` выплата часто меньше вложенного (убыток). В коде, отчёте и тестах называть величину «доход/выплата», а не «прибыль»
- [ ] защитить `rob()`: `investment >= 3` (плюс существующая проверка на вызове), отправка только при `money > 0`
- [ ] не отправлять/не грабить при некорректных суммах; `chance = 100` с внутренним `offer` 10 %
- [ ] написать тесты: отправка списывает деньги; при `money <= 0` отправки нет; возврат начисляет выплату в границах 60–140 % × год и не возвращает вложение (при `year == 1` допустим убыток); ограбление уменьшает инвестицию; `investment == 2` не падает; разграбление обнуляет; отказ не меняет деньги
- [ ] run tests — must pass before task 14

### Task 14: Новое событие `Marriage` и наследование престола

**Files:**
- Create: `events/marriage.py`
- Modify: `main.py`
- Create: `tests/test_marriage.py`

- [ ] реализовать событие по формулам раздела «Брак»: `should_fire()` → `False` при `king_age < 18`; если `married` и нет наследника — срабатывает ежегодно и в `start()` с вероятностью 25 % ставит `heir`; если не женат — свадебный бросок `chance = 15`, приданое, отказ
- [ ] добавить событие в `build_events` на седьмое место (после `Inheritance`) и расширить тест порядка; добавить тест связки с `Game.next_king` (смерть с `heir` → игра продолжается)
- [ ] написать тесты: не срабатывает до 18 лет; у женатого без наследника событие срабатывает ежегодно, наследник появляется при фиксированном рандоме, приданое повторно не выдаётся; у женатого с наследником не срабатывает; у неженатого используется бросок 15 %; согласие добавляет деньги и золото и ставит `married`; отказ повышает `anger`; `next_king` сбрасывает HP/возраст/`married`/`heir` и снижает `anger`
- [ ] run tests — must pass before task 15

### Task 15: Новое событие `War` и долг казны

**Files:**
- Create: `events/war.py`
- Modify: `main.py`
- Create: `tests/test_war.py`

- [ ] реализовать событие по формулам раздела «Война» (дань, бой, победа/поражение, возможная гибель короля), `chance = 10`, `should_fire()` при `year >= 3`
- [ ] дань считать `tribute = round(max(0, money) * 0.3) + 1000` (не бывает отрицательной); уплата при `tribute > money` уводит казну в минус (без клампа) и повышает `anger`; поражение списывает `round(abs(money) * frand(0.1, 0.3))`, то есть увеличивает долг по модулю
- [ ] приёмка долга: убедиться, что регресс-тесты `Vizier` (Task 8) и `Market` (Task 10) зелёные и вместе с войной покрывают цикл «долг → продажа → выход в плюс»; новых правок в `Vizier`/`Market` здесь не требуется
- [ ] добавить событие в `build_events` восьмым (после `Marriage`) и заменить тест порядка на полный список из 8 событий
- [ ] написать тесты: не срабатывает до 3-го года; уплата дани списывает деньги и повышает `anger`; дань больше казны → `money < 0`; при отрицательной казне дань не отрицательна; победа даёт золото/землю; поражение уменьшает армию, увеличивает долг по модулю и повышает `anger`; гибель короля при фиксированном рандоме; отказ без армии не ломает игру
- [ ] run tests — must pass before task 16

### Task 16: Проверить критерии приёмки

**Files:**
- Modify: `tests/test_game.py` (сценарный тест партии)
- Modify: `docs/plans/20261209-restore-playable-game.md` (отметки)

- [ ] проверить, что все требования Overview реализованы: все 8 событий включены в `build_events`, цикл не удваивает год, проигрыш возможен, долг казны работает
- [ ] проверить края: `money == 0` и `money < 0`, отрицательный ввод, пустой ответ (Enter) и EOF, `corn == 0`, армия == 0, `king_hp == 0` с наследником и без
- [ ] сценарный тест партии при фиксированном рандоме и `ScriptedInput`: сценарий задан явно (полная последовательность ответов `ScriptedInput` и `SequenceRandom` с очередями по методам), тест ассертит точную причину (`king_died`/`revolt`) и год окончания и должен падать при изменении сценария, а не подстраиваться — тест детерминирован, диапазон 10–20 лет (допустимо 5–25) остаётся ориентиром только для ручной проверки; после первого года население > 0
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
