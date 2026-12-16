# Stage 12.1 · согласование архитектуры «Переправы»

**Ready for Final Architecture Approval** · 15.12.2026 · master · исходный HEAD `10f269dfbbd741a959459e7155bcc41d0b5696e8`, дерево до работы чистое.

Проверены изменения по [трём замечаниям Stage 12](ARCHITECTURE_REVIEW.md#findings) и прямые зависимости. [Приоритет источников](../../ARCHITECTURE_BASELINE.md), MVP и Domain Model 1.0, TA, SE, PD и TS сохранены. [Исходные рекомендации](ARCHITECTURE_REVIEW_REPORT.md) относятся к прежней редакции. Полное ревью и аудит прототипа не повторялись.

## Решения владельца

|Решение|Итог Stage 12.1|
|---|---|
|AR-A01|**Accepted** · ADR-001, ADR-002, ADR-003, ADR-004, ADR-006, ADR-009, ADR-011|
|AR-A02|**Accepted** · ADR-005 (WF08 и Q14), ADR-008 (векторы и старый replay), ADR-010 (профиль SQLite), ADR-012 (барьеры и PD-03), ADR-014 (P7 и перенос). [Все обязательные условия и сроки](../../ARCHITECTURE_BASELINE.md#ar) сохранены по [матрице](ADR_REVIEW_MATRIX.md) и [листу Stage 12](ARCHITECTURE_APPROVAL_CHECKLIST.md). Свидетельства ещё нужны|
|AR-A03|**Proposed** · [ADR-007](../adr/007-scheduler.md) и [ADR-013](../adr/013-continuations.md) исправлены и переданы на отдельное решение|
|AR-A04|Сохранены [пределы сложности](ARCHITECTURE_REVIEW.md#cost). Достаточны явные вызовы, частная копия, одна рабочая БД и существующая локальная координация|

## V4 · закрытие на уровне спецификаций

|Замечание и решение|Первичный контракт → автор и точка → сохраняемое свидетельство|Инвариант и различающая проверка|
|---|---|---|
|AR-R01 · AR-D01 · закрыто|ADR-013 → [P2/P4/P6–P9](../../persistence/PERSISTENCE_CONTRACTS.md#authority) → Application при открытии и записи → [режим, происхождение, область B](../../persistence/PERSISTENCE_DATA_MODEL.md#authority)|I02/03/31/32, AC09/11/12 · P8 с VS2, полный G8 в VS5. [PCE-03/07/25/30](../../persistence/PERSISTENCE_COUNTEREXAMPLES.md#restore), Simulation 16/17 → унаследованное O и потерянный fork недействительны|
|AR-R02 · AR-D02 · закрыто|ADR-007 → [реестр](../../simulation/SIMULATION_SCHEDULER.md#register) и [владельцы](../MODULE_CONTRACTS.md) → Вр B.01, В B.04, Application P4 → [06/10/29/30/32/35](../../persistence/PERSISTENCE_DATA_MODEL.md#inventory)|I01/03–05/22/25/28/31/32, AC05/09–11/14 · G1/4/6/8 в VS1/4/5. PCE-01–06/10/26/27, Simulation 02/05/11 → [один исходный вход](../../testing/TESTING_STRATEGY.md#input), раздельные условия и квитанция|
|AR-R03 · AR-D03 · закрыто|ADR-007 → [профили](../../simulation/SIMULATION_ENGINE.md#slices) и [переход](../../simulation/SIMULATION_SCHEDULER.md#local) → Р/Т/Н/З/Д после D.04, И в E.04 и G.03 → 13/16/21/23/27/33/34|I15–17/20/29–32, AC07/08/11/12 · G1/7, VS1/2/4. PCE-16/27/28, Simulation 02/08/13 → [разные срезы](../../simulation/SIMULATION_INFORMATION_FLOW.md#local) до и после помощи|

Сверены соответствующие [I](../../domain/DOMAIN_INVARIANTS.md), [AC](../../planning/MVP_SCOPE.md#acceptance), [случаи Simulation](../../simulation/SIMULATION_COUNTEREXAMPLES.md), [PCE](../../persistence/PERSISTENCE_COUNTEREXAMPLES.md) и [матрица ожиданий](../../testing/TEST_COVERAGE_MATRIX.md#architecture). AR-R04–06 учтены на Stage 12. В [G8](../../simulation/SIMULATION_SCENARIOS.md#g8) уточнена и диаграмма одного ответа.

## Целевые проверки

**V1 · логический разбор восстановления.** [Обычное открытие](../../persistence/SAVE_LOAD_AND_SNAPSHOTS.md#backup) оставляет поколение g. Для аварийной активации под блокировкой одна метка в постоянном файле координации C устойчиво резервирует g+1. В отдельной БД закрепляются опись, происхождение и режим, затем проверка, переименование, барьеры и повторные [P7](../../persistence/SERIALIZATION_AND_VERSIONING.md#authority) и [P9](../../persistence/PERSISTENCE_INTEGRITY_AND_VALIDATION.md). [Протокол и доверенная граница](../../persistence/PERSISTENCE_TRANSACTIONS_AND_RECOVERY.md#authority) требуют единственного владельца и сохранности счётчика с P1.

- Одна копия X совместима как с последующим закрытием O, так и с созданием Y или обоими событиями. После каждого из двух повторных открытий прежние plan и fork Y отклоняются по поколению до поиска квитанции. Запись в X запрещена. P6 исходного файла остаётся заблокированным при его утрате.
- От проверенного нетерминального A явный P8 с B=(g+1,Y) даёт своё O и v=0. Повтор возвращает эту версию. Опись всех унаследованных V и исходная копия неизменны. Повторная активация требует ещё большего номера.
- Обрыв до завершения оставляет запрет записи до проверки опубликованной пары и барьеров. При недоказанной свежести доступно лишь чтение проверенных данных. Строгое разделение следует из монотонности внутри C. Локальный PK, хеш или вероятностный UUID не исключают потерянные ID. Откат всего каталога, подмена и независимые пишущие клоны вне гарантий.

**V2 · разбор входа.** Лимит 13 при 12 или несовместимая уступка останавливают допуск до совета без позиции. При допустимом плане Вр записывает одну позицию после проверок В и Д. Явный отказ на две петиции даёт в B.02 один ответ и два исхода. B.03 читает просьбу о повышении из B.01. При вето в B.04 остаётся обычная ставка рядом с исходной просьбой. Чтения будущего и второго приёма нет.

Обрыв после B.02 или доказанный откат до фиксации сохраняют прежнюю [границу](../STATE_AND_CONSISTENCY.md#commit) и курсор. При неопределённости действует P6. После долговечного успеха и потери ответа повтор возвращает прежний результат без симуляции. Тот же допустимый план на другом O требует нового подтверждения. [Точный replay](../../persistence/HISTORY_REPLAY_AND_BRANCHING.md#replay) получает исходный запрос, сверяет позицию, автора, условия и квитанцию одной V.

**V3 · расчёт.** В [локальном G7](../../simulation/SIMULATION_SCENARIOS.md#local) VS2 и VS4 покупка равна min(2, 2, ⌊3/3⌋) = 1. На выходе D.04 остаётся по одной мере нужды и предложения. Д завершает ограничения, ввоз и загрузка равны нулю. E.04 = min(1, 1, 1) = 1. F.01 за 3 покрывает остаток, голод G.03 = 2 − 1 − 1 = 0. Для H.04 доступна нулевая загрузка. Нет вызовов перевозок и случайности пути. Следующее A, загрузка, replay и развилка обязаны сохранить 1/0. В VS1 отдельное условие G1 даёт при лимитах 0/5/6/12 расход 0/3/6/12 без D–E. [План проверок](../../testing/VERTICAL_SLICE_TEST_PLAN.md) сохраняет независимость VS3 и VS4.

**V5 · целостность документации.** Сверены статусы в 14 файлах, трёх реестрах и [индексах](../../DOCUMENTATION_INDEX.md), пять наборов условий, изменённые строки расписания и их потребители. Локальные ссылки и якоря, ширина таблиц, состав изменений и `git diff --check` проверены. Изменён 41 Markdown-файл, добавлен только этот отчёт.

<a id="approval"></a>
## Окончательное согласование

- [ ] Владельцу принять ADR-007 по AR-D02/03 с указанными границами VS1/2/4.
- [ ] Владельцу принять ADR-013 по AR-D01 с доверенной локальной координацией и чтением при недоказанной свежести.
- [ ] После обоих решений отразить статусы в ADR и реестрах, подтвердить Architecture Baseline 1.0. Для Stage 13 Migration Plan требуется отдельное задание.

[Открытые вопросы](../../PROJECT_STATUS.md) включают Q14, WF08 и квалификацию среды. Результаты выше относятся к текстам и расчётам. Проверки реализации, H1–H3 и испытания носителя не проводились. Stage 13 и разработка не начаты.

<a id="files"></a>
## Файлы Stage 12.1

|Каталог|Изменённые документы|
|---|---|
|docs|[ARCHITECTURE_BASELINE](../../ARCHITECTURE_BASELINE.md) · [DOCUMENTATION_INDEX](../../DOCUMENTATION_INDEX.md) · [PROJECT_STATUS](../../PROJECT_STATUS.md)|
|docs/architecture|[ARCHITECTURE_DECISION_LOG](../ARCHITECTURE_DECISION_LOG.md) · [ARCHITECTURE_REQUIREMENTS_TRACEABILITY](../ARCHITECTURE_REQUIREMENTS_TRACEABILITY.md) · [MODULE_CONTRACTS](../MODULE_CONTRACTS.md) · [STATE_AND_CONSISTENCY](../STATE_AND_CONSISTENCY.md)|
|docs/architecture/adr|[ADR-001](../adr/001-boundaries.md) · [ADR-002](../adr/002-state.md) · [ADR-003](../adr/003-commit.md) · [ADR-004](../adr/004-visibility.md) · [ADR-005](../adr/005-migration.md) · [ADR-006](../adr/006-time.md) · [ADR-007](../adr/007-scheduler.md) · [ADR-008](../adr/008-random-inputs.md) · [ADR-009](../adr/009-delivery.md) · [ADR-010](../adr/010-storage.md) · [ADR-011](../adr/011-snapshots.md) · [ADR-012](../adr/012-commit-recovery.md) · [ADR-013](../adr/013-continuations.md) · [ADR-014](../adr/014-save-format.md)|
|docs/architecture/review|ARCHITECTURE_FINALIZATION_REPORT.md (новый)|
|docs/persistence|[HISTORY_REPLAY_AND_BRANCHING](../../persistence/HISTORY_REPLAY_AND_BRANCHING.md) · [PERSISTENCE_ARCHITECTURE](../../persistence/PERSISTENCE_ARCHITECTURE.md) · [PERSISTENCE_CONTRACTS](../../persistence/PERSISTENCE_CONTRACTS.md) · [PERSISTENCE_COUNTEREXAMPLES](../../persistence/PERSISTENCE_COUNTEREXAMPLES.md) · [PERSISTENCE_DATA_MODEL](../../persistence/PERSISTENCE_DATA_MODEL.md) · [PERSISTENCE_DECISION_LOG](../../persistence/PERSISTENCE_DECISION_LOG.md) · [PERSISTENCE_INTEGRITY_AND_VALIDATION](../../persistence/PERSISTENCE_INTEGRITY_AND_VALIDATION.md) · [PERSISTENCE_REQUIREMENTS_TRACEABILITY](../../persistence/PERSISTENCE_REQUIREMENTS_TRACEABILITY.md) · [PERSISTENCE_TRANSACTIONS_AND_RECOVERY](../../persistence/PERSISTENCE_TRANSACTIONS_AND_RECOVERY.md) · [SAVE_LOAD_AND_SNAPSHOTS](../../persistence/SAVE_LOAD_AND_SNAPSHOTS.md) · [SERIALIZATION_AND_VERSIONING](../../persistence/SERIALIZATION_AND_VERSIONING.md)|
|docs/simulation|[SIMULATION_COUNTEREXAMPLES](../../simulation/SIMULATION_COUNTEREXAMPLES.md) · [SIMULATION_DECISION_LOG](../../simulation/SIMULATION_DECISION_LOG.md) · [SIMULATION_ENGINE](../../simulation/SIMULATION_ENGINE.md) · [SIMULATION_INFORMATION_FLOW](../../simulation/SIMULATION_INFORMATION_FLOW.md) · [SIMULATION_SCENARIOS](../../simulation/SIMULATION_SCENARIOS.md) · [SIMULATION_SCHEDULER](../../simulation/SIMULATION_SCHEDULER.md)|
|docs/testing|[TESTING_STRATEGY](../../testing/TESTING_STRATEGY.md) · [TEST_COVERAGE_MATRIX](../../testing/TEST_COVERAGE_MATRIX.md) · [VERTICAL_SLICE_TEST_PLAN](../../testing/VERTICAL_SLICE_TEST_PLAN.md)|
