# Карта документации Euforia

Начните с [состояния проекта](PROJECT_STATUS.md) и нужной строки [согласованных решений](ARCHITECTURE_BASELINE.md). Для работы с файлами сначала [AGENTS.md](../AGENTS.md). Дальше достаточно одного маршрута и указанных в нём ID. При смене сессии передавайте редакцию, задачу, ссылки, результаты и отклонения.

## Где искать основание

В каждой строке читать слева направо. Последняя колонка нужна для уточнения, примеров или проверки происхождения. Старые review и handoff фиксируют состояние на своём этапе.

|Раздел и задача|Первичный документ → контракт|Дополнительная опора|
|---|---|---|
|История и переход от прототипа|[Концепция](Euforia-Architecture.md) для исходного замысла, [аудит](audit/CODEBASE_AUDIT.md) для прежних фактов → [разрывы](audit/GAP_ANALYSIS.md)|[Поправки ревью](audit/AUDIT_REVIEW.md), [трассировка](audit/REQUIREMENTS_TRACEABILITY.md), [старый план](plans/20261209-restore-playable-game.md) только как история|
|Продукт и приёмка|[Решения](planning/MVP_DECISION_LOG.md#owner) → [MVP_SCOPE](planning/MVP_SCOPE.md#acceptance) → [G](planning/MVP_GAMEPLAY_SCENARIOS.md) или [VS](planning/MVP_VERTICAL_SLICES.md)|[Вопросы](planning/MVP_OPEN_QUESTIONS.md), [трассы](planning/MVP_REQUIREMENTS_TRACEABILITY.md), [итоги](planning/MVP_FINALIZATION_REPORT.md)|
|Предметные правила|[OD](domain/DOMAIN_DECISION_LOG.md) → [D](domain/DOMAIN_MODEL.md) → [владельцы](domain/DOMAIN_OWNERSHIP.md), [операции](domain/DOMAIN_INTERACTIONS.md), [I](domain/DOMAIN_INVARIANTS.md)|[Словарь](domain/DOMAIN_GLOSSARY.md), [расчёты](domain/DOMAIN_VALIDATION.md), [разрешение замечаний](domain/DOMAIN_FINALIZATION_REPORT.md#matrix)|
|Модули и рабочий процесс|[Реестр](architecture/ARCHITECTURE_DECISION_LOG.md) → нужный ADR из [индекса](ARCHITECTURE_BASELINE.md) → [контракты](architecture/MODULE_CONTRACTS.md)|[Состояние](architecture/STATE_AND_CONSISTENCY.md), [сцены](architecture/ARCHITECTURE_SCENARIOS.md), [workflow](architecture/DEVELOPMENT_WORKFLOW.md), [переход](architecture/MIGRATION_OPTIONS.md)|
|Симуляция|[Решения](simulation/SIMULATION_DECISION_LOG.md) → [движок](simulation/SIMULATION_ENGINE.md) → строка [Scheduler](simulation/SIMULATION_SCHEDULER.md#register)|По предмету [сроки](simulation/SCHEDULED_OBLIGATIONS.md), [RNG](simulation/RANDOMNESS_AND_DETERMINISM.md), [сведения](simulation/SIMULATION_INFORMATION_FLOW.md), [трассы G](simulation/SIMULATION_SCENARIOS.md)|
|Хранение|[Решения](persistence/PERSISTENCE_DECISION_LOG.md) с [PD](ARCHITECTURE_BASELINE.md#pd) → [P1–P10](persistence/PERSISTENCE_CONTRACTS.md) → [целостность](persistence/PERSISTENCE_INTEGRITY_AND_VALIDATION.md)|[Секции](persistence/PERSISTENCE_DATA_MODEL.md), [отказы](persistence/PERSISTENCE_TRANSACTIONS_AND_RECOVERY.md), [снимки](persistence/SAVE_LOAD_AND_SNAPSHOTS.md), [ветви](persistence/HISTORY_REPLAY_AND_BRANCHING.md), [версии](persistence/SERIALIZATION_AND_VERSIONING.md)|
|Проверки · Stage 11 с [TS](ARCHITECTURE_BASELINE.md#ts)|[Семейство и источник](testing/TEST_COVERAGE_MATRIX.md) → [метод](testing/TESTING_STRATEGY.md) → [минимум VS](testing/VERTICAL_SLICE_TEST_PLAN.md)|[Исторический отчёт](testing/TESTING_STRATEGY_REPORT.md). Ожидания задают исходные AC, D, I и согласованные контракты|
|Stage 12 · история ревью|[Итог ревью](architecture/review/ARCHITECTURE_REVIEW_REPORT.md) → [проверки и замечания AR-R](architecture/review/ARCHITECTURE_REVIEW.md#findings) → [вердикты ADR](architecture/review/ADR_REVIEW_MATRIX.md)|[Исходный лист Stage 12](architecture/review/ARCHITECTURE_APPROVAL_CHECKLIST.md)|
|Stage 12.1 · согласование|[Отчёт и проверки V1–V5](architecture/review/ARCHITECTURE_FINALIZATION_REPORT.md) → [статусы и условия](ARCHITECTURE_BASELINE.md#ar)|Stage 13 · Architecture Baseline 1.0 утверждена, 14 Accepted, включая [ADR-007](architecture/adr/007-scheduler.md) и [ADR-013](architecture/adr/013-continuations.md)|
|Stage 13 · переход|[Отчёт и передача](migration/MIGRATION_REPORT.md) → [план WF08](migration/MIGRATION_PLAN.md) → [матрица переноса](migration/LEGACY_REUSE_MATRIX.md)|[MP-01–08](migration/MIGRATION_PLAN.md#mp), Б выбран, TRANSFER открыт|
|Stage 14–15 · [IR-01–IR-05](architecture/DEVELOPMENT_WORKFLOW.md#ir)|[План](implementation/IMPLEMENTATION_ROADMAP.md) → [PF](implementation/PREFLIGHT_CHECKLIST.md) ([принятый формат G1](implementation/PF07_G1_FORMAT.md), [WP05-D01/D02](ARCHITECTURE_BASELINE.md#wp05), [PF-12 до WP-06](implementation/PREFLIGHT_CHECKLIST.md#pf12), [среда](implementation/PREFLIGHT_CHECKLIST.md#pf03), [зависимости разработки](../requirements-dev.txt)) → [пакеты и задачи VS1](implementation/VS1_TASKS.md#wp)|[Задание и ревью](implementation/TASK_EXECUTION_GUIDE.md) · [отчёт](implementation/IMPLEMENTATION_ROADMAP_REPORT.md)|

## Минимальные маршруты

1. **Основания утверждения архитектуры** · [лист владельца](architecture/review/ARCHITECTURE_FINALIZATION_REPORT.md#approval) → исправленный ADR и целевая проверка → строка ADR в основе → сам ADR и связанная гарантия в [матрице](testing/TEST_COVERAGE_MATRIX.md#architecture). Раскрыть спорный AC или I.
2. **Предметная операция** · строка D → владелец и [основание](domain/DOMAIN_INVARIANTS.md#grounds) → расчёт G и соответствующее семейство I.
3. **Simulation Engine** · строка Scheduler → [время](simulation/SIMULATION_TIME_AND_LIFECYCLE.md) → нужный вход или срок → [контроль стадии](simulation/SIMULATION_STATE_AND_VALIDATION.md#checks) и отрицательная проба.
4. **Persistence** · строка P → нужная секция и уровень целостности → соответствующий [PCE](persistence/PERSISTENCE_COUNTEREXAMPLES.md) и [матрица отказов](testing/TESTING_STRATEGY.md#fault).
5. **Тест** · ID из матрицы → первичный критерий и ручной расчёт → [данные](testing/TESTING_STRATEGY.md#data) и профиль запуска. Для гипотез сначала [протокол](domain/DOMAIN_FINALIZATION_REPORT.md#research).
6. **Вертикальный срез** · продуктовая строка VS → тот же раздел плана проверок → только связанные G, контракты и [карточка передачи](architecture/DEVELOPMENT_WORKFLOW.md).
7. **Ревью кода** · задача и исходный HEAD → разница файлов → затронутые авторы и права → строки матрицы и отрицательные пробы → повтор по [правилам ревью](testing/TESTING_STRATEGY.md#workflow).
