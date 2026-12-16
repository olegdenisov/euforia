# AGENTS.md

Euforia MVP 1.0 «Переправа» — автономная текстовая игра Python 3. Русские интерфейс, комментарии и сообщения коммитов, отступ 4 пробела. План Stage 14 согласован. Stage 15 начат по [IR-01–IR-05](docs/architecture/DEVELOPMENT_WORKFLOW.md#ir). Основной инструмент VS1 — Codex.

- [Статус](docs/PROJECT_STATUS.md) → [Architecture Baseline 1.0](docs/ARCHITECTURE_BASELINE.md) → [Implementation Roadmap](docs/implementation/IMPLEMENTATION_ROADMAP.md). Приоритет у решения владельца, затем MVP, Domain Model, Stage 8–10 и уточнений Stage 11 по правилам основы. Прототип служит источником сравнительных проб.
- Выбрать разрешённую задачу [PF](docs/implementation/PREFLIGHT_CHECKLIST.md) или [пакет VS1](docs/implementation/VS1_TASKS.md#wp) в пределах задания. Для каждой задачи проверить предшественников по IR-02, читать её строку, названные первичные разделы и затронутые интерфейсы. Изменения требований, архитектуры, гарантий и границ вернуть владельцу.
- Прототип заморожен. euforia/ и tests_mvp/ изолировать от старых модулей, ввода, тестов и сохранений. Из корня в [venv PF-03](docs/implementation/PREFLIGHT_CHECKLIST.md#pf03) выполнять `python3 -X utf8 check_mvp.py`. Запуск `python3 -X utf8 -m euforia` появится с CLI. Целевые тесты, отрицательная проба и регрессии по [стратегии](docs/testing/TESTING_STRATEGY.md#readiness).
- Сверить корень, HEAD, статус, индекс и новые файлы до и после. Сохранить чужие изменения. Ветки, worktree и локальные коммиты принятых пакетов допустимы только по IR-03. Для push, merge, rebase, reset, force push и удаления чужих изменений получить отдельное разрешение владельца. Передать фактический diff и результаты на [независимое ревью](docs/implementation/TASK_EXECUTION_GUIDE.md#handoff) в новой сессии.
- По TS-06 обновлять основу при согласовании решений, статус при завершении этапа или среза, [карту](docs/DOCUMENTATION_INDEX.md) при изменении структуры. Сохранять исторические отчёты.

## Замороженный прототип · только для справки

Инструкции ниже применимы исключительно к анализу и сравнительным проверкам старого кода. Они не задают требований к `euforia/` и `tests_mvp/`.

Python 3 text game — a clone of the Soviet «Королевство Эйфория». No dependencies, no packaging, no CI: a flat set of modules run from the repo root. UI strings, comments and commit messages are Russian; keep new UI text Russian.

### Commands

- Play: `python3 main.py` (interactive; clears the terminal and reads stdin)
- Tests: `cd tests && python3 -m unittest test_ask -v`
  - Running discovery from the repo root does **not** work: `test_events.py` has an `IndentationError` and `test_caravan.py` is an infinite interactive loop, not a unittest module.
  - Tests rely on `sys.path.append('..')`, so they only import correctly with `tests/` as the working directory.
- No formatter/linter/typechecker is configured; match surrounding style (4-space indents, docstrings/comments in Russian).

### Structure and wiring

- `main.py` is the only entry point. It constructs `Say` → `Ask(say)` → `Data(ask)` → `Info(data)` → `Act(data, ask)`, then the enabled events.
- Modules are flat and imported by basename (`from data import Data`); there are no packages or `__init__.py`. `main.py` injects the events directory with `sys.path.append('./events')`, so event modules use flat imports too (`from event import Event`).
- Events subclass `events/event.py::Event`, take `(data, say, ask)`, implement `start()`, and are activated by adding an instance to the `events` list in `main.py`. `Event.invoke()` calls `start()` unconditionally — the probabilities in `Data.probability` are legacy and unused; each event decides internally whether to fire (e.g. `Caravan.start`).
- `Caravan` is the only event that currently works and the only one enabled. `market.py`, `distribute.py`, `church.py`, `inheritance.py` reference old module-level globals (`data`, `say`, `ask`, `act`) that no longer exist and will crash if enabled; they need rewriting to use the instance attributes before use.
- `stock.py` is a standalone price-model experiment that runs a 40-year simulation on import; it is not part of the game.

### Conventions and gotchas

- Keep I/O and randomness injectable: `Ask` accepts `input_func`/random functions, `Say` accepts `print_func`, and tests swap them in. New logic should use `self.ask` / `self.say`, not bare `input()`, `random`, or `print`.
- `ask.rand(min, max)` is `random.randrange`, so `max` is **exclusive**. `ask.dice(p)` means `randrange(100) < p`, i.e. percent probability.
- `ask.number(prompt, max)` clamps to `max` and returns `(value, error, msg)`, not a bare int; `-1` signals a parse failure.
- `main.py` calls `locale.setlocale(LC_ALL, 'ru_RU.utf-8')` for `{:n}` number grouping; scripts and tests that don't go through `main.py` run without it (and the locale is not present on every machine). Don't add locale-dependent formatting to modules that tests import.
- Known wiring bug: `main.py` calls `act.meet_new_year()` both before the loop and at the top of it, so the first turn advances two years.
