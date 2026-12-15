---
stage: 10
status: Proposed
---

# Stage 10 · проект долговременного хранения «Переправы»

**Stage 10 — Persistence Design · Proposed · Ready for Persistence Design Review.**

## 1. Резюме

Рекомендуется одна локальная база SQLite на кампанию. При каждом подтверждении сохраняется весь результат перехода, включая готовое следующее открытие либо финал. Приложение возвращает успех после долговечной записи. Для проверки судьбы команды сохраняется квитанция. Старый выбор доступен через самостоятельное продолжение с общим неизменяемым прошлым. Обычная загрузка не требует пересчёта истории.

Готов проект для ревью. Реализация, доказательство свойств носителя и приёмка MVP впереди. Блокирующих расхождений в исходных правилах не выявлено.

## 2. Исследованная редакция

15.12.2026, репозиторий Euforia, ветвь `master`, HEAD `266c040bac7a72877ea91c9e8bce35ae61c2fc3d`, комплект Stage 9. Перед началом рабочее дерево чистое, локальная ветвь опережала origin/master на 11 коммитов. Проверены [AGENTS.md](../../AGENTS.md), фактические расположения материалов и существующая последовательность ADR-001–ADR-009.

## 3. Источники и приоритет

Задание Stage 10 и явные решения владельца имеют приоритет. Далее действуют утверждённые MVP и Domain Model, согласованная основа Stage 8, затем Stage 9. Review использованы вместе с последующей финализацией. Концепция и наблюдения прототипа задают контекст. Для свойств носителя проверены первичные материалы SQLite по [атомарности](https://www.sqlite.org/atomiccommit.html), [синхронизации](https://www.sqlite.org/pragma.html#pragma_synchronous), [транзакциям](https://www.sqlite.org/lang_transaction.html) и [резервированию](https://www.sqlite.org/backup.html). Ограничения и другие ссылки приведены в соответствующих разделах проекта.

|Каталог|Материалы исходной редакции|
|---|---|
|docs|[Euforia-Architecture](../Euforia-Architecture.md)|
|docs/architecture|[ARCHITECTURE_DECISION_LOG](../architecture/ARCHITECTURE_DECISION_LOG.md) · [ARCHITECTURE_REQUIREMENTS_TRACEABILITY](../architecture/ARCHITECTURE_REQUIREMENTS_TRACEABILITY.md) · [ARCHITECTURE_SCENARIOS](../architecture/ARCHITECTURE_SCENARIOS.md) · [DEVELOPMENT_WORKFLOW](../architecture/DEVELOPMENT_WORKFLOW.md) · [MIGRATION_OPTIONS](../architecture/MIGRATION_OPTIONS.md) · [MODULE_CONTRACTS](../architecture/MODULE_CONTRACTS.md) · [SIMULATION_ENGINE_HANDOFF](../architecture/SIMULATION_ENGINE_HANDOFF.md) · [STATE_AND_CONSISTENCY](../architecture/STATE_AND_CONSISTENCY.md) · [TECHNICAL_ARCHITECTURE](../architecture/TECHNICAL_ARCHITECTURE.md) · [TECHNICAL_ARCHITECTURE_REPORT](../architecture/TECHNICAL_ARCHITECTURE_REPORT.md) · [TECHNOLOGY_STACK](../architecture/TECHNOLOGY_STACK.md)|
|docs/architecture/adr|[001-boundaries](../architecture/adr/001-boundaries.md) · [002-state](../architecture/adr/002-state.md) · [003-commit](../architecture/adr/003-commit.md) · [004-visibility](../architecture/adr/004-visibility.md) · [005-migration](../architecture/adr/005-migration.md) · [006-time](../architecture/adr/006-time.md) · [007-scheduler](../architecture/adr/007-scheduler.md) · [008-random-inputs](../architecture/adr/008-random-inputs.md) · [009-delivery](../architecture/adr/009-delivery.md)|
|docs/audit|[AUDIT_REVIEW](../audit/AUDIT_REVIEW.md) · [CODEBASE_AUDIT](../audit/CODEBASE_AUDIT.md) · [GAP_ANALYSIS](../audit/GAP_ANALYSIS.md) · [REQUIREMENTS_TRACEABILITY](../audit/REQUIREMENTS_TRACEABILITY.md)|
|docs/domain|[DOMAIN_DECISION_LOG](../domain/DOMAIN_DECISION_LOG.md) · [DOMAIN_DESIGN_REPORT](../domain/DOMAIN_DESIGN_REPORT.md) · [DOMAIN_FINALIZATION_REPORT](../domain/DOMAIN_FINALIZATION_REPORT.md) · [DOMAIN_GLOSSARY](../domain/DOMAIN_GLOSSARY.md) · [DOMAIN_INTERACTIONS](../domain/DOMAIN_INTERACTIONS.md) · [DOMAIN_INVARIANTS](../domain/DOMAIN_INVARIANTS.md) · [DOMAIN_MODEL](../domain/DOMAIN_MODEL.md) · [DOMAIN_OWNERSHIP](../domain/DOMAIN_OWNERSHIP.md) · [DOMAIN_REQUIREMENTS_TRACEABILITY](../domain/DOMAIN_REQUIREMENTS_TRACEABILITY.md) · [DOMAIN_VALIDATION](../domain/DOMAIN_VALIDATION.md) · [TECHNICAL_ARCHITECTURE_HANDOFF](../domain/TECHNICAL_ARCHITECTURE_HANDOFF.md)|
|docs/domain/review|[DOMAIN_APPROVAL_CHECKLIST](../domain/review/DOMAIN_APPROVAL_CHECKLIST.md) · [DOMAIN_COUNTEREXAMPLES](../domain/review/DOMAIN_COUNTEREXAMPLES.md) · [DOMAIN_DECISION_REVIEW](../domain/review/DOMAIN_DECISION_REVIEW.md) · [DOMAIN_MODEL_REVIEW](../domain/review/DOMAIN_MODEL_REVIEW.md)|
|docs/planning|[MVP_DECISION_LOG](../planning/MVP_DECISION_LOG.md) · [MVP_FINALIZATION_REPORT](../planning/MVP_FINALIZATION_REPORT.md) · [MVP_GAMEPLAY_SCENARIOS](../planning/MVP_GAMEPLAY_SCENARIOS.md) · [MVP_OPEN_QUESTIONS](../planning/MVP_OPEN_QUESTIONS.md) · [MVP_REQUIREMENTS_TRACEABILITY](../planning/MVP_REQUIREMENTS_TRACEABILITY.md) · [MVP_SCOPE](../planning/MVP_SCOPE.md) · [MVP_VERTICAL_SLICES](../planning/MVP_VERTICAL_SLICES.md)|
|docs/planning/review|[MVP_APPROVAL_CHECKLIST](../planning/review/MVP_APPROVAL_CHECKLIST.md) · [MVP_DECISION_REVIEW](../planning/review/MVP_DECISION_REVIEW.md) · [MVP_REVIEW](../planning/review/MVP_REVIEW.md)|
|docs/simulation|[PERSISTENCE_DESIGN_HANDOFF](../simulation/PERSISTENCE_DESIGN_HANDOFF.md) · [RANDOMNESS_AND_DETERMINISM](../simulation/RANDOMNESS_AND_DETERMINISM.md) · [SCHEDULED_OBLIGATIONS](../simulation/SCHEDULED_OBLIGATIONS.md) · [SIMULATION_COUNTEREXAMPLES](../simulation/SIMULATION_COUNTEREXAMPLES.md) · [SIMULATION_DECISION_LOG](../simulation/SIMULATION_DECISION_LOG.md) · [SIMULATION_ENGINE](../simulation/SIMULATION_ENGINE.md) · [SIMULATION_ENGINE_REPORT](../simulation/SIMULATION_ENGINE_REPORT.md) · [SIMULATION_INFORMATION_FLOW](../simulation/SIMULATION_INFORMATION_FLOW.md) · [SIMULATION_REPLAY_AND_DIAGNOSTICS](../simulation/SIMULATION_REPLAY_AND_DIAGNOSTICS.md) · [SIMULATION_REQUIREMENTS_TRACEABILITY](../simulation/SIMULATION_REQUIREMENTS_TRACEABILITY.md) · [SIMULATION_SCENARIOS](../simulation/SIMULATION_SCENARIOS.md) · [SIMULATION_SCHEDULER](../simulation/SIMULATION_SCHEDULER.md) · [SIMULATION_STATE_AND_VALIDATION](../simulation/SIMULATION_STATE_AND_VALIDATION.md) · [SIMULATION_TIME_AND_LIFECYCLE](../simulation/SIMULATION_TIME_AND_LIFECYCLE.md) · [TESTING_STRATEGY_HANDOFF](../simulation/TESTING_STRATEGY_HANDOFF.md)|

## 4. Согласованная основа

В [журнале](PERSISTENCE_DECISION_LOG.md#baseline) зафиксировано согласование владельцем ADR-001–ADR-009, TA-01–TA-05 и SE-01–SE-06. Сохранены П1–П3, F1–F10, R01–R10, OD-01–OD-04 и DM-R01–DM-R13. Пример существенного разночтения — «один платёж» в проверке повтора G8 означает однократность каждого исполнения. Уточнённая проба включает частный платёж 12 и казённый 6, налоговая база 18. Приоритеты и последствия других разночтений приведены в журнале. Изменений задним числом нет.

## 5–7. Альтернативы, архитектура и технология

Обычная перезапись JSON допускает частичный результат. Поколения файлов решают задачу при собственном протоколе синхронизации, выбора поколения и поиска подтверждений. Полная нормализация SQLite усложняет ранние срезы. Для PostgreSQL отсутствует требование отдельной службы. Предлагается гибрид SQLite с реляционными ключами, FK и каноническими секциями. Копия всей согласованной кампании использует тот же формат.

Текущее состояние первично. Снимок дополнен значимыми фактами, проверяемыми потоками и всеми принятыми входами. Изолированная история без входов недостаточна для replay, одни входы не дают независимого эталона доставок. Полный Event Sourcing исключён. Внутри года Simulation работает в памяти с предметными владельцами. Приложение координирует один внешний порт, адаптер не исполняет предметные правила.

## 8–10. Контракты, фиксация и восстановление

P1/P4/P8 добавляют проверенную границу, P2/P3 читают голову и конкретную V, P5/P6 проверяют подтверждение и неизвестный исход, P7 определяет совместимость, P9 закрепляет или загружает, P10 читает путь replay. Предметные стороны закрываются вместе с лентой, доставками, происхождением и квитанцией под проверкой версии и ключа. Для профиля DELETE с EXTRA требуются подтверждённые барьеры и корректный локальный носитель. Отдельно проверяется готовность сборки и файловой системы.

При доказанном отказе остаётся прежняя граница. При неизвестном исходе остановить изменения, восстановить исходный контейнер, проверить ключ, основание и целый результат. Лишь доказанное отсутствие при прежнем основании разрешает повторную подготовку. Потеря ответа после успеха требует чтения. При повреждении изолировать данные и сверять целое поколение копии, не смешивать таблицы.

## 11–14. Сохранения, ветви, повтор, версии и миграции

- P9 сохраняет ссылку на подтверждённое A1, ожидание либо финал. Все закрытия доступны. Новое продолжение от нетерминальной V получает своё O, собственное настоящее и префикс исходных фактов. Отдельного формата обмена и слияния нет.
- Воспроизведение одной истории сравнивает точные значения и идентичность на каждой границе. X/Y после общего предка сравниваются по соответствию происхождения и ролей. В N04 дополнительно проверяются одинаковые фактические внешние условия, различия результатов допускаются.
- Кодек сохраняет целые и дроби без float. Манифест различает 16 осей, включая позиции, алгоритм, преобразование, распределение и физическое отображение. Встраиваются данные условий, код доступен только из доверенной поставки. Нет автоматического перехода на последнюю редакцию.
- При втором поддерживаемом формате нужен испытанный переход с резервом, сверкой всего дерева и атомарной публикацией. Необратимая потеря смысла означает несовместимость. Перенос кода прототипа за пределами Stage 10.

## 15. Самопроверка проекта

|Пункты проверки из задания|Результат анализа и место проверки|
|---|---|
|1–5. MVP, Domain, ADR, TA и SE|Сопоставлены с [журналом](PERSISTENCE_DECISION_LOG.md) и матрицей. Правила и технические статусы сохранены|
|6–8. Передача, владение и первичность|В [реестре](PERSISTENCE_DATA_MODEL.md#inventory) 36 строк, все 11 областей и пять групп N07. Вр владеет сроком, Т применением ремонта, Д платежом, И свидетельством|
|9–12. Атомарность, долговечность, неопределённость и повтор|Прослежены старый и новый комплекты, запрет повторного расчёта до P6, возврат прежней квитанции. Отдельная проверка носителя обязательна|
|13–18. Сроки, случайность, изоляция, точность, память и знания|Сопоставлены [I01–I32](PERSISTENCE_INTEGRITY_AND_VALIDATION.md), входы, исходы и контрпримеры. Проверены различия между правом, фактом, доставкой и оценкой|
|19–20. Редакции и перенос|Разделены допуск к чтению, продолжению и replay, проверены проектные исходы прерывания миграции|
|21–23. Приёмка, срезы и связи|Сверены множества и пары, включая AC и VS по каждому требованию. VS1 локален, VS3 и VS4 после VS2, объединение в VS5|
|24–28. Объём, согласованность, ссылки и минимальность|Различены обязательный путь и отложенные расширения. Сверены входы и результаты портов, манифест и указатели. Дублирующих нормативных документов нет|

Дополнительно пройден ряд сценариев на уровне контрактов. Ниже указаны **ожидаемые** свидетельства.

|Сценарий|Что должно различаться или сохраниться|
|---|---|
|G1|Лимиты 0/5/6/12 при цене 3, парный платёж и однократное потребление|
|G2|Комплект за 12 с двумя днями и двумя связками. Прогноз на A, применение в C.01 один раз|
|G3|Обе стороны пути, предел мест, защита денег, приоритеты груза, память 1/2/1 и сигналы цен|
|G4|Поступления 10 и 25, следующий заказ 12 только во втором случае, один срок нормы|
|G5|Промежуточный ноль позиции и иной срок памяти ничьей, обе демографические доли и источники посева|
|G6|Ответ, льгота, причины, предупреждение и преемник, повторная совместность лишает мандата|
|G7|Одинаковая видимая история при разных чужих кассах, отдельные E.04 и G.03|
|G8|Два B.02 и один C.01, раздельные X/Y, 12 + 6 и остатки 0/3/15 в t+2|
|G9|Три исхода, прежняя V после финала, живые на A годов 18–20, тест 198–200 отдельно, обязательные серии и пары|

## 16. Что проверено вычислительно

Выполнена статическая сверка Markdown и множеств идентификаторов. По 18 новым файлам проверены строки статуса, ширина 40 таблиц по числу колонок, парность ограждений, наличие 15 разделов каждого ADR и цели 373 внутренних ссылок, включая явные якоря. Проверены отдельные строки 36 типов данных, 32 инвариантов и 31 контрпримера. Mermaid проверен по тексту без графического рендеринга. Эксперименты с БД, сериализатором, питанием и игровым кодом не проводились. Значения объёма — [расчёт при заданных допущениях](SAVE_LOAD_AND_SNAPSHOTS.md#growth), не результаты измерений.

## 17. Трассировка

[Матрица Stage 10](PERSISTENCE_REQUIREMENTS_TRACEABILITY.md) сохраняет 135 ID и 165 связей с 54 GAP. По каждому ID совпадает категория, всего 52 M, 33 M/W, 49 W, 1 C. Сохранены 62 пары AC–G с раскрытием диапазонов. В обе стороны сопоставлены связи требований с GAP, AC и VS. Для 81 строки с AC и VS приведены механизмы, для четырёх организационных требований нет самостоятельного контракта хранения. Функциональные GAP и приёмка открыты.

## 18–20. Предложения, вопросы и риски

Пять новых ADR перечислены в разделе 23. Все Proposed. ADR-C12 и ADR-C13 получили проектное покрытие в части MVP и остаются кандидатами. У Q12 есть конкретное предложение, но нет эксплуатационного доказательства. Q10–Q11 требуют проверки поведения реализации. N02, N06, Q15, DM-R14–DM-R16, H1–H3 открыты. Версии Python, проверка рабочего процесса Q14 и сопоставление WF08 здесь не утверждаются.

|Риск|Последствие|Как проверить или ограничить|
|---|---|---|
|Носитель не соблюдает барьеры|Утрата уже выданного успеха|Отдельная квалификация профиля и испытания питания. При неопределённости блокировка|
|Потерян файл всей кампании|Теряются и общие предки|Копия полного дерева и опись. Не обещать защиту без исправной копии|
|Слишком велика история или стоимость проверок|Рост времени открытия, записи и памяти|Профиль 20/200, измерить расход при X/Y и переборе исполнений до оптимизации|
|Утрачена редакция или изменено значение точки|Некорректный повтор и иной момент работы|Матрица P7, сохранение доверенных определений и испытание версии перед её поддержкой|
|Скрытое состояние попало в диагностику клиента|Изменяется доступный выбор|Отдельный контекст проверки, парные G7 на загрузке, в том числе ошибки|
|Конфликт новых ID после восстановления копии|Чужая квитанция или повторное действие|Запрет двух изменяемых копий, новое продолжение от достоверной V, проверка пути|

<a id="owner"></a>
## 21. Решения для владельца

Нового предметного согласования для завершения проекта не требуется. На ревью предлагается подтвердить границы эксплуатационных обещаний. Выбор конкретной машины нужен до замеров. Технические варианты делегированы для проектирования, окончательное принятие ADR остаётся за Stage 12.

|Предмет|Рекомендуемый вариант, преимущества и цена|Альтернатива, преимущества и цена|Последствия выбора|
|---|---|---|---|
|Локальная поставка и конкурентный доступ|Одна SQLite на кампанию, один процесс-владелец. Простая проверка ключа и восстановления, другой процесс получает отказ|Поколения файлов без зависимости от SQLite. Потребуются свой индекс, блокировки и доказательство переключения|Проверить сборку SQLite, VFS и задержку устойчивой записи с VS1. Не снижать гарантию подтверждения|
|Доступная глубина истории|Сохранять каждую подтверждённую V, общие префиксы без удаления. Прямое возобновление и разбор, рост объёма|Редкие физические снимки с реконструкцией. Экономия места, более дорогое чтение и зависимость от старых исполнителей|Рекомендуется полная доступность. При превышении H1 вернуться к стратегии с теми же гарантиями AC11–AC12|
|Перенос и поддержка версий|Один формат целой кампании и объявленный набор редакций. Меньше преобразований, нет гарантии бессрочного продолжения|Отдельный обменный формат и длительный архив старых сред. Удобнее обмен, дороже безопасность и испытания миграций|Расширять поддержку только после появления потребителя и проверенного пути переноса|
|Условия проверки H1|Согласовать до замера реальный локальный компьютер с документированными CPU, ОС, Python, SQLite/VFS, носителем и режимом кеша. Воспроизводимый ориентир, ограниченная переносимость|Несколько эталонных конфигураций. Лучше видны различия платформ, дороже повторы и разбор отклонений|Сохранить утверждённые цели без изменения, результаты других систем учитывать отдельно|

## 22. Вход Stage 11

[Дополнение](TESTING_STRATEGY_HANDOFF.md) к [накопительной передаче](../simulation/TESTING_STRATEGY_HANDOFF.md) задаёт 16 классов проверок и матрицу отказов. Обязательны все G1–G9, AC15–AC18, 100 seed × 3 стратегии, 200 последовательных отчётов технической кампании, строгие пары и испытания с пятью новыми игроками. Набор инструментов остаётся открытым. Stage 11 не начат.

## 23. Созданные файлы и навигация

Только новые Markdown-файлы. Ранее существовавшие файлы не изменены.

|В docs/persistence/|Назначение|
|---|---|
|[PERSISTENCE_ARCHITECTURE.md](PERSISTENCE_ARCHITECTURE.md)|Границы, сравнение носителей и моделей, срезы и эволюция|
|[PERSISTENCE_DATA_MODEL.md](PERSISTENCE_DATA_MODEL.md)|Реестр и схема|
|[PERSISTENCE_CONTRACTS.md](PERSISTENCE_CONTRACTS.md)|P1–P10, гарантии, псевдокод|
|[PERSISTENCE_TRANSACTIONS_AND_RECOVERY.md](PERSISTENCE_TRANSACTIONS_AND_RECOVERY.md)|Фиксация, отказы, блокировка и подтверждения|
|[SAVE_LOAD_AND_SNAPSHOTS.md](SAVE_LOAD_AND_SNAPSHOTS.md)|Жизненный цикл, копии, рост|
|[HISTORY_REPLAY_AND_BRANCHING.md](HISTORY_REPLAY_AND_BRANCHING.md)|Входы, случайность, история и независимые продолжения|
|[SERIALIZATION_AND_VERSIONING.md](SERIALIZATION_AND_VERSIONING.md)|Кодек, совместимость и перенос|
|[PERSISTENCE_INTEGRITY_AND_VALIDATION.md](PERSISTENCE_INTEGRITY_AND_VALIDATION.md)|I01–I32, безопасность и сведения|
|[PERSISTENCE_COUNTEREXAMPLES.md](PERSISTENCE_COUNTEREXAMPLES.md)|PCE-01–PCE-31 и связь с 20 случаями Stage 9|
|[PERSISTENCE_REQUIREMENTS_TRACEABILITY.md](PERSISTENCE_REQUIREMENTS_TRACEABILITY.md)|Требования, решения, доказательства и срезы|
|[PERSISTENCE_DECISION_LOG.md](PERSISTENCE_DECISION_LOG.md)|Согласованная основа, приоритеты, открытые вопросы|
|[PERSISTENCE_DESIGN_REPORT.md](PERSISTENCE_DESIGN_REPORT.md)|Настоящий отчёт|
|[TESTING_STRATEGY_HANDOFF.md](TESTING_STRATEGY_HANDOFF.md)|Дополнительные требования к будущим проверкам|

|В docs/architecture/adr/|Тема|
|---|---|
|[010-storage.md](../architecture/adr/010-storage.md)|ADR-010 · SQLite и физическая модель|
|[011-snapshots.md](../architecture/adr/011-snapshots.md)|ADR-011 · снимки, история и входы|
|[012-commit-recovery.md](../architecture/adr/012-commit-recovery.md)|ADR-012 · долговечность и неизвестный исход|
|[013-continuations.md](../architecture/adr/013-continuations.md)|ADR-013 · идентичность продолжений|
|[014-save-format.md](../architecture/adr/014-save-format.md)|ADR-014 · сериализация, версии и совместимость|

## 24. Ограничения

Результат — проектные контракты и ожидаемые свидетельства. Код, рабочие БД, миграции, зависимости, тесты, конфигурация и службы не создавались и не менялись. Не доказаны устойчивость записи при сбоях, производительность, совместимость конкретных сборок, баланс и достижимость приёмочных исходов. Итоговый статус относится к готовности материалов к ревью.
