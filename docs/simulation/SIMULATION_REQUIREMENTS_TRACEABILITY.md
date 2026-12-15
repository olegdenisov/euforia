---
stage: 9
status: Proposed
---

# Трассируемость Stage 9

**Proposed · проектное покрытие.** Первичный текст [требований](../audit/REQUIREMENTS_TRACEABILITY.md) и [карточки GAP](../audit/GAP_ANALYSIS.md#register) сохраняют исходные статусы. Границы объёма задаёт [MVP](../planning/MVP_REQUIREMENTS_TRACEABILITY.md), предметные соответствия — [Stage 7](../domain/DOMAIN_REQUIREMENTS_TRACEABILITY.md), рабочую основу — [Stage 8](../architecture/ARCHITECTURE_REQUIREMENTS_TRACEABILITY.md). Связь с проектом не закрывает ни одного функционального GAP.

## Ключ механизмов и свидетельства

Код в последнем столбце первичных строк связывает требование с механизмом и его ответственностью. Движок обеспечивает порядок и изоляцию, предметные результаты требуют владельцев, публикация и подтверждение — приложения и хранения. Этап указывает, где уточнять или получать доказательство. Приёмка только в общей редакции VS5.

|Механизм|Правила, инварианты и срезы|Контроль и ответственная сторона|
|---|---|---|
|[Время](SIMULATION_TIME_AND_LIFECYCLE.md)|D01 D14 D15 I03 I26 I27, VS1–VS5|Прямо Вр и координатор, итог с К и В. G6 G9, AC01 AC06 AC13. Stage 9 порядок, Stage 11 финал|
|[Порядок](SIMULATION_SCHEDULER.md#dependencies)|D03 D04 D06 D09 D10 I15 I16 I23 I28, VS2–VS5|Прямо координатор. G2–G5 G8, AC04 AC10 AC11. Stage 9 лаги, Stage 11 цикл и недоступное чтение|
|[Срок](SCHEDULED_OBLIGATIONS.md)|D08 D12 D13 D16 I22 I24 I25 I28, VS3–VS5|Вр с В, О и Т. G2 G4 G6 G8, AC09 AC10 AC12. Stage 10 сохранность, Stage 11 повтор|
|[Обмен](SIMULATION_SCHEDULER.md#allocation)|D04–D09 D11 I05–I08 I14–I21 I24, VS1–VS5|Совместно Р, Х, З, Д, Т и Н. G1–G5 G8, AC02 AC04 AC05 AC08. Stage 11 порядок и стороны|
|[Пакет](SIMULATION_STATE_AND_VALIDATION.md#batch)|D02–D05 D09 D16 I06–I13 I19 I21, VS2–VS5|Совместно владельцы. G4 G5 G7, AC03 AC08 AC14. Stage 11 эквивалентность и нули|
|[Управление](SIMULATION_TIME_AND_LIFECYCLE.md#year)|D12–D15 I04 I22 I25–I27, VS4–VS5|В, О и К в порядке движка. G4 G6 G9, AC01 AC05 AC06. Stage 11 контроль мандата|
|[Вход](RANDOMNESS_AND_DETERMINISM.md)|D04 D16 I11 I28 I31 I32, VS2–VS5|Прямо simulation и Вр. G5 G8 G9, AC02 AC11. Stage 10 состояния, Stage 11 равные воздействия|
|[Сведения](SIMULATION_INFORMATION_FLOW.md)|D04–D06 D12 D16 I01 I04 I29 I30, VS1–VS5|И с владельцами, приложение. G7 G9, AC07 AC13 AC14. Stage 11 парные миры до и после загрузки|
|[Кандидат](SIMULATION_STATE_AND_VALIDATION.md#ops)|D01–D16 I01–I32, VS1–VS5|Координатор и авторы операций. G1–G8, AC08 AC09. Stage 11 снимок до отказа и сверка каждой стороны|
|[Клиент](SIMULATION_ENGINE.md)|D01 D12 I01–I05 I29, VS1–VS5|Приложение и адаптеры. G1 G7–G9, AC13 AC14. Stage 11 запуск без сети, зависимостей UI и скрытых записей|
|[Хранение](PERSISTENCE_DESIGN_HANDOFF.md)|D01 D16 I02 I28 I30–I32, VS1–VS5|Приложение и хранение. G2 G4 G6 G8, AC09 AC12. Stage 10 прерывание и квитанция|
|[Повтор](SIMULATION_REPLAY_AND_DIAGNOSTICS.md)|D01 D16 I02 I19 I29–I32, VS1–VS5|Приложение с повторным вызовом движка. G3 G7–G9, AC11 AC15. Stage 11 разность до величины|
|[Испытание](TESTING_STRATEGY_HANDOFF.md)|Все применимые I, VS1–VS5|Stage 11 проверяющий. G1–G9, AC15–AC18, конечный запуск и серии|
|[Гипотеза](../domain/DOMAIN_FINALIZATION_REPORT.md#research)|D10 D11 D13 D15 I23 I25 I27, VS2–VS5|Исследования Q15. G3–G6 G9, AC02 AC16–AC18. Требуются измерения и решение по результатам|
|[Организация](../architecture/DEVELOPMENT_WORKFLOW.md)|WF01–WF08 в объёме MVP|Владелец и разработка. Stage 11 Q14, Stage 12 ревью, Stage 13 WF08. Отдельные свидетельства переноса контекста и сравнения прототипа|

## Утверждённые решения

[П1](../planning/MVP_DECISION_LOG.md#owner) — F1 кампания, F2 календарь и интерфейс, F9 самостоятельность и сведения, F10 продолжение. Контроли времени, клиента, публикации и replay. П2 — F3 население, F4 производство, F5 рынки, F6 собственность и казна, F7 переправа. Контроли пакетов, обмена и срока. П3 — F1, F6, F8 власть, F9. Контроли права, ответа, мандата и исхода. [ADR-001–ADR-005 и TA-01–TA-05](SIMULATION_DECISION_LOG.md#base) проверяются по отдельной таблице с привязкой к G и VS.

|[Решение владельца](../domain/DOMAIN_DECISION_LOG.md#owner7)|Ограничение перехода|Свидетельство|
|---|---|---|
|OD-01|Максимальный выпуск по допустимым входам, защиты, всё свободное в продажу, покупки по средствам. Предполагаемый сбыт не меняет сев|C.03–E.03, G3, G5, I06 I11 I16|
|OD-02|Единица за круг хозяйству равного ранга. Изменение ориентира только при споре за тот же дефицит|G3, при спросе 9 и 1 на две меры итог 1/1, I19|
|OD-03|Применяется редакция D01–D16 с DM-R01–DM-R13. D10 остаётся гипотезой первой пробы. Срок и рабочее правило сохраняются независимо от предстоящего исследования|Таблица поправок ниже, G1–G9 и I01–I32|
|OD-04|Открыты DM-R14–DM-R16, N02, N06, Q15, H1–H3. Сохраняются Q10–Q12, до реализации нужны Q14 и WF08|Свидетельства Stage 10 и Stage 11, последующие ревью и проверка перехода|

|[Поправка MVP](../planning/MVP_REQUIREMENTS_TRACEABILITY.md#findings)|Применение в движке|Свидетельство|
|---|---|---|
|R01|Защита D и E|G3 и G5, AC04 AC05 AC08|
|R02|U/S до порчи, N02 открыта|G1 G3 G9, AC04 AC08 AC16 AC18|
|R03|Заработок раньше D, последующая мощность отдельно|G1 G2 и N04 в G9, AC02 AC05 AC18|
|R04|Ответ, льгота, причины и платёж отдельно|G4 G6 G8, AC05 AC06 AC10 AC11|
|R05|Равные ряды, разрешённые сводки|G7 G9, AC02 AC07 AC11 AC18|
|R06|Состав каждого A и денежный резерв|G5 G6 G9, AC01 AC08 AC12|
|R07|Возобновление посева и физическое исчерпание|G5 G9, AC03 AC08 AC16 AC18|
|R08|Своё A, совместное подтверждение|G8 G9, AC09 AC11 AC12|
|R09|Разделение протоколов|G9, AC15–AC18|
|R10|Границы VS2, срок VS4, WF08|G1 G4 G6 G7 G8, AC05 AC06 AC09 AC12 AC14 AC17|

|[Stage 7](../domain/DOMAIN_FINALIZATION_REPORT.md#matrix)|Что проверяет Stage 9|Различающий пример|
|---|---|---|
|DM-R01|Отдельная память спора|G3, места 1/2/1 → 2/2|
|DM-R02|Доли Н по потоку|G5, двадцать ожиданий 0,4 → 8|
|DM-R03|Основание пополнения с нуля|G5, после потери из двух остаётся участок|
|DM-R04|Максимальный выбор и фактический выпуск|G3, остатки 3/5/7|
|DM-R05|Защита до исхода еды|G3, веса 2/1, G5 защита 6 из 10|
|DM-R06|Свои права и общий префикс|G8, два исполнения без переноса команды|
|DM-R07|Два измерения и проверка права|G7, 1 до помощи и 0 после|
|DM-R08|Оплаченная работа влияет на покупку артели|G8, 12 и 6, V=18|
|DM-R09|Сверка основания, сторон, затрат, выживших и срока|G1 G2 G5 G8, I17 и дубли|
|DM-R10|Два усечения, недобор и бремя|G4, V=7/8 → уплата 0/1|
|DM-R11|Разные сбросы З, Н, Р|G5, ничья через ноль, G8 после загрузки|
|DM-R12|Срок и метрики голода|G9, 18–20 и 198–200, группы отдельно от мер|
|DM-R13|Полнота указателя|R01 с G5, R03 с N04 и все первичные пары|

## Критерии и сценарии

Вторая колонка строго по [§13 MVP](../planning/MVP_SCOPE.md#acceptance). Проверки механизмов выше и [трассы](SIMULATION_SCENARIOS.md) могут добавлять различающие примеры без изменения этого указателя.

|AC|Сценарии|Что предъявить|
|---|---|---|
|AC01|G6 G9|A1, три исхода, терминальная граница|
|AC02|G1 G2 G3 G9|Два строгих сравнения законных расходов|
|AC03|G5|Раздельные пределы урожая и труд следующего года|
|AC04|G1 G2 G3 G4 G5|Вместимость, приоритеты, деньги и цены|
|AC05|G1 G2 G3 G4|Сверка налога, бюджета и следующей покупки|
|AC06|G4 G6|Серии причин, ответы, вето и преемство|
|AC07|G4 G7|Скрытые входы и изменение разрешённых условий|
|AC08|G1 G2 G3 G4 G5 G6 G7 G8|Инварианты операций и года, неизменность истории|
|AC09|G8|Сбой стороны, записи, потеря подтверждения|
|AC10|G2 G4 G6 G8|Совпадение сроков и отклонение цикла|
|AC11|G3 G4 G6 G7 G8 G9|Точное равенство на каждой границе и первая разница|
|AC12|G2 G4 G6 G8|Восстановление, повреждения, версии и ссылки|
|AC13|G1 G7 G8 G9|Русский CLI и автономный путь до финала|
|AC14|G3 G7 G8|Авторы, пакет, политика и вариант данных|
|AC15|G1 G2 G3 G4 G5 G6 G7 G8 G9|Конечный запуск и намеренное расхождение|
|AC16|G9|100 × 3 и 200 последовательных отчётов|
|AC17|G9|Замеры H1 и решение по каждому превышению|
|AC18|G9|H2 и H3, объяснения людей и парные пробы|

<a id="primary"></a>
## Первичные строки

Согл. — согласованное основание, Рек. — рекомендация, Выв. — аналитический вывод, Вопр. — вопрос источника. M — обязательная часть, M/W — включена лишь часть, W — отложено, C — условное средство. Ссылка ID ведёт к исходной формулировке. Для W сохраняется вопрос и причина отсрочки из Stage 8. Для SI07 проверка изоляции обязательна по N04, выбор именно C3 отложен. Коды D в предметной колонке обозначают правила домена. Строки WF01, WF02, WF04, WF07 проверяются по организационным свидетельствам вне игрового AC.


### FR

|ID|Основание и объём|GAP|Предмет и контроль Stage 7–8|AC|VS|Механизм Stage 9 или граница|
|---|---|---|---|---|---|---|
|[FR01](../audit/REQUIREMENTS_TRACEABILITY.md#fr01)|Согл. M/W|GAP-001, GAP-002|F1 · Q01 · Срок и старт D15 I03 I27 G9|AC01, AC02|VS5|Время|
|[FR02](../audit/REQUIREMENTS_TRACEABILITY.md#fr02)|Согл. M|GAP-002, GAP-035|F8 · Q02 · Мандат D12 I04 I26 G6|AC06|VS4|Управление|
|[FR03](../audit/REQUIREMENTS_TRACEABILITY.md#fr03)|Согл. M/W|GAP-002|F1 · Q02 · Преемство D14 I26 I27 G6 G9|AC01, AC06|VS4, VS5|Время, Управление|
|[FR04](../audit/REQUIREMENTS_TRACEABILITY.md#fr04)|Согл. W|GAP-002|Q18 · —|—|—|Отложено. Другие игровые роли требуют новых мандатов|
|[FR05](../audit/REQUIREMENTS_TRACEABILITY.md#fr05)|Согл. M/W|GAP-001, GAP-002|F1 · Q01 · Итог D15 I27 G9|AC01, AC18|VS5|Время, Управление|
|[FR06](../audit/REQUIREMENTS_TRACEABILITY.md#fr06)|Согл. M/W|GAP-003, GAP-009|F2 · Q04 · Открытие D15 I03 I28 G8|AC01, AC10|VS1, VS5|Время, Сведения, Клиент|
|[FR07](../audit/REQUIREMENTS_TRACEABILITY.md#fr07)|Согл. M/W|GAP-003, GAP-011|F2 · Q04 · Пропуск D13 I25 I28 G6 G8|AC06, AC10|VS4|Управление, Срок|
|[FR08](../audit/REQUIREMENTS_TRACEABILITY.md#fr08)|Согл. W|GAP-019|Q16 · —|—|—|Отложено. Географическая карта ждёт пространственного клиента|
|[FR09](../audit/REQUIREMENTS_TRACEABILITY.md#fr09)|Согл. M/W|GAP-018|F1 · Q01 · Редакция D15 I02 I32 G9|AC01, AC14|VS5|Клиент, Хранение|
|[FR10](../audit/REQUIREMENTS_TRACEABILITY.md#fr10)|Вопр. M|GAP-001|F1 · Q01 · Развилка D15 I27 I29 G9|AC01, AC02, AC18|VS5|Время, Клиент, Испытание, Гипотеза|

### DR

|ID|Основание и объём|GAP|Предмет и контроль Stage 7–8|AC|VS|Механизм Stage 9 или граница|
|---|---|---|---|---|---|---|
|[DR01](../audit/REQUIREMENTS_TRACEABILITY.md#dr01)|Согл. M/W|GAP-019|F5 · Q01 · Путь D07 I18 G3|AC04|VS3|Обмен|
|[DR02](../audit/REQUIREMENTS_TRACEABILITY.md#dr02)|Согл. M/W|GAP-020|F4 · Q03 · Погода D04 I11 G5|AC03|VS2|Пакет, Вход|
|[DR03](../audit/REQUIREMENTS_TRACEABILITY.md#dr03)|Согл. M/W|GAP-021|F7 · Q03 · Ремонт D08 D12 I18 I24 G2 G3|AC04, AC10|VS3|Порядок, Срок, Обмен|
|[DR04](../audit/REQUIREMENTS_TRACEABILITY.md#dr04)|Согл. W|GAP-021|Q18 · —|—|—|Отложено. Поселения и урбанизация требуют модели услуг и миграции|
|[DR05](../audit/REQUIREMENTS_TRACEABILITY.md#dr05)|Согл. W|GAP-020|Q18 · —|—|—|Отложено. Система катастроф и спасения ждёт модели риска. В F7 только ограничение пути|
|[DR06](../audit/REQUIREMENTS_TRACEABILITY.md#dr06)|Согл. M|GAP-025, GAP-031|F5 · Q03 · Обмен D06 D07 I16 I17 I18 G3 I19 G5|AC04, AC08|VS3|Порядок, Обмен|
|[DR07](../audit/REQUIREMENTS_TRACEABILITY.md#dr07)|Согл. M/W|GAP-028, GAP-048|F4 · Q06 · Выпуск D04 I07 I11 G5|AC03, AC08|VS2|Пакет|
|[DR08](../audit/REQUIREMENTS_TRACEABILITY.md#dr08)|Согл. M/W|GAP-026|F6 · Q06 · Держатель D01 D05 I02 I06 I12 G1 G5|AC08, AC14|VS1, VS2|Обмен, Пакет|
|[DR09](../audit/REQUIREMENTS_TRACEABILITY.md#dr09)|Согл. W|GAP-026, GAP-032|Q18 · —|—|—|Отложено. Прибыль, выплаты и реинвестиции требуют финансов предприятия. Учитывается лишь выручка F6|
|[DR10](../audit/REQUIREMENTS_TRACEABILITY.md#dr10)|Согл. M/W|GAP-027|F3 · Q06 · Труд D03 I08 G2 G5|AC03, AC08|VS2, VS3|Обмен, Пакет|
|[DR11](../audit/REQUIREMENTS_TRACEABILITY.md#dr11)|Согл. M/W|GAP-028|F4 · Q07 · Посев D04 D11 I11 I13 G5 D05|AC03|VS2|Обмен, Пакет, Гипотеза|
|[DR12](../audit/REQUIREMENTS_TRACEABILITY.md#dr12)|Согл. W|GAP-028|Q18 · —|—|—|Отложено. Промышленность и энергетика требуют цепочек ресурсов и мощностей|
|[DR13](../audit/REQUIREMENTS_TRACEABILITY.md#dr13)|Согл. M/W|GAP-033|F6 · Q08 · Сбор D09 D12 I21 I22 G4 D13|AC05, AC06|VS4|Управление, Обмен|
|[DR14](../audit/REQUIREMENTS_TRACEABILITY.md#dr14)|Согл. M/W|GAP-033|F6 · Q03 · Казна D08 D09 I05 I14 G1 G4|AC05, AC08|VS1, VS4|Обмен|
|[DR15](../audit/REQUIREMENTS_TRACEABILITY.md#dr15)|Согл. W|GAP-034|Q18 · —|—|—|Отложено. Кредит, разные валюты и эмиссия требуют обязательств. В F6 одна закрытая денежная масса|
|[DR16](../audit/REQUIREMENTS_TRACEABILITY.md#dr16)|Согл. W|GAP-034|Q18 · —|—|—|Отложено. Банки и рынки капитала зависят от долга и прав собственности|
|[DR17](../audit/REQUIREMENTS_TRACEABILITY.md#dr17)|Согл. W|GAP-031|Q18 · —|—|—|Отложено. Нет внешней страны для импорта или эмбарго. Предел внутреннего обмена задан DR06|
|[DR18](../audit/REQUIREMENTS_TRACEABILITY.md#dr18)|Согл. M/W|GAP-022|F3 · Q06 · Жители D03 I09 G5 D02 D16|AC03, AC08|VS2|Пакет|
|[DR19](../audit/REQUIREMENTS_TRACEABILITY.md#dr19)|Согл. M/W|GAP-023|F3 · Q06 · Положение дворов D01 D03 I09 I14 I25 G4 G6|AC05, AC06|VS2, VS4|Управление, Пакет, Сведения|
|[DR20](../audit/REQUIREMENTS_TRACEABILITY.md#dr20)|Согл. W|GAP-024|Q02 · —|—|—|Отложено. Семьи, династии и наследование требуют отдельных прав. В F1 только смена носителя власти|
|[DR21](../audit/REQUIREMENTS_TRACEABILITY.md#dr21)|Согл. W|GAP-022|Q18 · —|—|—|Отложено. Миграция потребует переноса людей между местами и пересчёта труда|
|[DR22](../audit/REQUIREMENTS_TRACEABILITY.md#dr22)|Согл. W|GAP-024, GAP-048|Q18 · —|—|—|Отложено. Биографии и выделение лиц ждут сверки с агрегатами. Мандат не добавляет жителей|
|[DR23](../audit/REQUIREMENTS_TRACEABILITY.md#dr23)|Согл. W|GAP-054|Q18 · —|—|—|Отложено. Здравоохранение и образование требуют поставщиков услуг и охвата|
|[DR24](../audit/REQUIREMENTS_TRACEABILITY.md#dr24)|Согл. W|GAP-023|Q18 · —|—|—|Отложено. Религия требует отдельных общин, веры и организаций|
|[DR25](../audit/REQUIREMENTS_TRACEABILITY.md#dr25)|Согл. W|GAP-023|Q18 · —|—|—|Отложено. Культура и идентичности зависят от самостоятельных признаков и каналов|
|[DR26](../audit/REQUIREMENTS_TRACEABILITY.md#dr26)|Согл. M/W|GAP-054|F6 · Q03 · Закупка D08 I20 G1 G2|AC02, AC05, AC08|VS1, VS3, VS4, VS5|Обмен|
|[DR27](../audit/REQUIREMENTS_TRACEABILITY.md#dr27)|Согл. W|GAP-054|Q18 · —|—|—|Отложено. Правопорядок и преступность требуют права и доверия к институтам|
|[DR28](../audit/REQUIREMENTS_TRACEABILITY.md#dr28)|Согл. M/W|GAP-035|F8 · Q08 · Согласие D12 I04 I22 G4 G6|AC06|VS4|Управление, Сведения|
|[DR29](../audit/REQUIREMENTS_TRACEABILITY.md#dr29)|Согл. M/W|GAP-037|F8 · Q02 · Признание D13 D14 I25 I26 G4 G6|AC01, AC06|VS4, VS5|Управление, Сведения|
|[DR30](../audit/REQUIREMENTS_TRACEABILITY.md#dr30)|Согл. W|GAP-035, GAP-037|Q08 · —|—|—|Отложено. Длительные реформы, ведомства и коррупция требуют новых стадий. Годовая уступка их не реализует|
|[DR31](../audit/REQUIREMENTS_TRACEABILITY.md#dr31)|Согл. M/W|GAP-036|F8 · Q08 · Норма D12 I22 G4 G6|AC05, AC06|VS4|Управление, Срок|
|[DR32](../audit/REQUIREMENTS_TRACEABILITY.md#dr32)|Согл. W|GAP-035|Q18 · —|—|—|Отложено. Делегирование регионам зависит от новых бюджетов и прав|
|[DR33](../audit/REQUIREMENTS_TRACEABILITY.md#dr33)|Согл. W|GAP-037|Q18 · —|—|—|Отложено. Организации и выборы потребуют представительства и членства|
|[DR34](../audit/REQUIREMENTS_TRACEABILITY.md#dr34)|Согл. M/W|GAP-037|F8 · Q08 · Протест D13 I25 I26 G6|AC06|VS4|Управление|
|[DR35](../audit/REQUIREMENTS_TRACEABILITY.md#dr35)|Согл. W|GAP-037|Q18 · —|—|—|Отложено. Динамические идеологии требуют самостоятельной модели предпочтений|
|[DR36](../audit/REQUIREMENTS_TRACEABILITY.md#dr36)|Согл. W|GAP-038|Q18 · —|—|—|Отложено. Разделение технологии, знания и внедрения нужно для будущих исследований|
|[DR37](../audit/REQUIREMENTS_TRACEABILITY.md#dr37)|Согл. W|GAP-038|Q18 · —|—|—|Отложено. Открытия и трансфер зависят от держателей знаний и проектов|
|[DR38](../audit/REQUIREMENTS_TRACEABILITY.md#dr38)|Согл. W|GAP-038|Q18 · —|—|—|Отложено. Эффекты освоения войдут вместе с принимающими производствами|
|[DR39](../audit/REQUIREMENTS_TRACEABILITY.md#dr39)|Согл. W|GAP-039|Q18 · —|—|—|Отложено. Дипломатия и колонизация требуют других субъектов и территориальных прав|
|[DR40](../audit/REQUIREMENTS_TRACEABILITY.md#dr40)|Согл. W|GAP-040|Q18 · —|—|—|Отложено. Военная область требует дополнительного учёта людей и снабжения|
|[DR41](../audit/REQUIREMENTS_TRACEABILITY.md#dr41)|Рек. W|GAP-040|Q18 · —|—|—|Отложено. Предварительная классификация военных объектов не нужна до DR40|
|[DR42](../audit/REQUIREMENTS_TRACEABILITY.md#dr42)|Согл. W|GAP-041|Q18 · —|—|—|Отложено. Разведка требует противостоящих субъектов. Ограничение сведений уже в DA05|
|[DR43](../audit/REQUIREMENTS_TRACEABILITY.md#dr43)|Согл. W|GAP-041|Q18 · —|—|—|Отложено. Связь и СМИ потребуют самостоятельного распространения сообщений|
|[DR44](../audit/REQUIREMENTS_TRACEABILITY.md#dr44)|Согл. M|GAP-030|F5 · Q09 · Сигнал D10 I23 G1 G3|AC04|VS2, VS3|Порядок, Обмен, Гипотеза|
|[DR45](../audit/REQUIREMENTS_TRACEABILITY.md#dr45)|Согл. M|GAP-029|F3 · Q07 · Потребление D05 I07 I10 G1 G5|AC03, AC08|VS1, VS2|Обмен, Пакет|

### AR

|ID|Основание и объём|GAP|Предмет и контроль Stage 7–8|AC|VS|Механизм Stage 9 или граница|
|---|---|---|---|---|---|---|
|[AR01](../audit/REQUIREMENTS_TRACEABILITY.md#ar01)|Согл. M|GAP-004|Q10 · Границы областей I01 G7|AC14|VS1, VS5|Кандидат, Клиент|
|[AR02](../audit/REQUIREMENTS_TRACEABILITY.md#ar02)|Согл. M|GAP-004|Q10 · Действие и адаптер I01 I04 G7 G8|AC14|VS1, VS5|Клиент, Хранение|
|[AR03](../audit/REQUIREMENTS_TRACEABILITY.md#ar03)|Согл. M/W|GAP-004, GAP-053|F2 · Q10 · Независимый ввод I01 I03 G7 G8|AC13, AC14|VS1, VS5|Клиент|
|[AR04](../audit/REQUIREMENTS_TRACEABILITY.md#ar04)|Согл. M|GAP-018|Q12 · Условия D15 I02 I32 G3 G8|AC14|VS3, VS5|Клиент, Хранение, Повтор|
|[AR05](../audit/REQUIREMENTS_TRACEABILITY.md#ar05)|Согл. M|GAP-047|Q10 · Решение и агрегаты D03 I01 I09 G7 G9|AC14, AC17|VS2, VS5|Пакет, Кандидат, Сведения|
|[AR06](../audit/REQUIREMENTS_TRACEABILITY.md#ar06)|Рек. W|GAP-047|Q16 · —|—|—|Отложено. Конкретная раскладка гибридной модели по подсистемам ждёт профиля|
|[AR07](../audit/REQUIREMENTS_TRACEABILITY.md#ar07)|Согл. M|GAP-005|Q06 · Запрос I01 I02 G7 G8|AC08, AC14|VS1, VS5|Кандидат, Сведения, Клиент|
|[AR08](../audit/REQUIREMENTS_TRACEABILITY.md#ar08)|Согл. M|GAP-007|Q10 · Намерение I01 I04 G7|AC07, AC14|VS1, VS4|Кандидат, Сведения, Клиент|
|[AR09](../audit/REQUIREMENTS_TRACEABILITY.md#ar09)|Согл. M|GAP-007|Q10 · Факт D16 I30 I31 G8|AC09|VS1, VS5|Кандидат, Сведения, Хранение|
|[AR10](../audit/REQUIREMENTS_TRACEABILITY.md#ar10)|Согл. M|GAP-007, GAP-011|F7, F8 · Q09 · Срок D08 D13 I28 G2 G6|AC10|VS3, VS4|Срок, Хранение|
|[AR11](../audit/REQUIREMENTS_TRACEABILITY.md#ar11)|Согл. M|GAP-008|Q10 · Целая операция I17 I31 G1 G8|AC08, AC09|VS1, VS5|Кандидат, Хранение|
|[AR12](../audit/REQUIREMENTS_TRACEABILITY.md#ar12)|Согл. M|GAP-008, GAP-014|Q10 · Запись факта D16 I30 I31 G8|AC09, AC12|VS1, VS5|Кандидат, Хранение, Повтор|
|[AR13](../audit/REQUIREMENTS_TRACEABILITY.md#ar13)|Рек. W|GAP-007|Q10 · —|—|—|Отложено. Типизированная шина не обязательна при прямом внутреннем контракте|
|[AR14](../audit/REQUIREMENTS_TRACEABILITY.md#ar14)|Вопр. W|GAP-004|Q10 · —|—|—|Отложено. Внешний API ждёт второго клиента. Внутренние запросы проверяются по AR08|

### NF

|ID|Основание и объём|GAP|Предмет и контроль Stage 7–8|AC|VS|Механизм Stage 9 или граница|
|---|---|---|---|---|---|---|
|[NF01](../audit/REQUIREMENTS_TRACEABILITY.md#nf01)|Согл. M|GAP-013|F10 · Q11 · Равенство D16 I32 G8 G9|AC11|VS5|Вход, Повтор|
|[NF02](../audit/REQUIREMENTS_TRACEABILITY.md#nf02)|Согл. M|GAP-013, GAP-047|Q11 · Перестановка I19 I32 G3 G8 G9|AC11, AC17|VS5|Вход, Повтор|
|[NF03](../audit/REQUIREMENTS_TRACEABILITY.md#nf03)|Вопр. W|GAP-048|Q16 · —|—|—|Отложено. Допуск иной модели нужен до смены детализации|
|[NF04](../audit/REQUIREMENTS_TRACEABILITY.md#nf04)|Согл. M|GAP-047|Q14 · Профиль H1 I32 G9|AC17|VS5|Испытание, Гипотеза|
|[NF05](../audit/REQUIREMENTS_TRACEABILITY.md#nf05)|Вопр. M|GAP-046|Q15 · Точность D02 I07 I14 I32 G9|AC08, AC16, AC17|VS5|Пакет, Повтор, Испытание|
|[NF06](../audit/REQUIREMENTS_TRACEABILITY.md#nf06)|Согл. M/W|GAP-047|Q10 · Группы D03 I09 I32 G7 G9|AC11, AC14, AC17|VS2, VS5|Пакет, Испытание|
|[NF07](../audit/REQUIREMENTS_TRACEABILITY.md#nf07)|Вопр. M|GAP-013|Q11 · Граница D16 I32 G8|AC11|VS5|Вход, Повтор|

### DA

|ID|Основание и объём|GAP|Предмет и контроль Stage 7–8|AC|VS|Механизм Stage 9 или граница|
|---|---|---|---|---|---|---|
|[DA01](../audit/REQUIREMENTS_TRACEABILITY.md#da01)|Согл. M|GAP-005|Q06 · Авторитетный факт I01 G7|AC08, AC14|VS1, VS5|Кандидат|
|[DA02](../audit/REQUIREMENTS_TRACEABILITY.md#da02)|Согл. M|GAP-014|Q12 · Прошлое D16 I30 G8 G9|AC08, AC12|VS1, VS5|Хранение, Повтор|
|[DA03](../audit/REQUIREMENTS_TRACEABILITY.md#da03)|Согл. M|GAP-006|Q06 · Ссылка D01 I02 G6 G8|AC08, AC12|VS1, VS5|Кандидат, Хранение, Повтор|
|[DA04](../audit/REQUIREMENTS_TRACEABILITY.md#da04)|Согл. M|GAP-014|F10 · Q12 · Свидетельство D16 I30 I31 G8|AC09, AC12|VS1, VS5|Хранение, Повтор|
|[DA05](../audit/REQUIREMENTS_TRACEABILITY.md#da05)|Согл. M|GAP-041|F9 · Q13 · Знание I29 G7 G9 I30|AC07, AC11|VS2, VS4|Сведения, Повтор|
|[DA06](../audit/REQUIREMENTS_TRACEABILITY.md#da06)|Согл. W|GAP-048|Q16 · —|—|—|Отложено. Сверка преобразований понадобится при смене детализации|
|[DA07](../audit/REQUIREMENTS_TRACEABILITY.md#da07)|Согл. M/W|GAP-018|F1 · Q12 · Старт D15 I02 I27 G9|AC01, AC14|VS5|Хранение, Повтор|
|[DA08](../audit/REQUIREMENTS_TRACEABILITY.md#da08)|Согл. M|GAP-015, GAP-017|F10 · Q12 · Ожидание D16 I28 I32 G8|AC12|VS3, VS5|Срок, Хранение, Повтор|
|[DA09](../audit/REQUIREMENTS_TRACEABILITY.md#da09)|Согл. M/W|GAP-017|Q12 · Перенос D16 I02 I32 G8|AC12|VS5|Хранение, Повтор|
|[DA10](../audit/REQUIREMENTS_TRACEABILITY.md#da10)|Согл. M|GAP-016|F10 · Q12 · Принятые входы D16 I03 I32 G8 G9 D01|AC11, AC12|VS1, VS5|Хранение, Повтор|
|[DA11](../audit/REQUIREMENTS_TRACEABILITY.md#da11)|Рек. W|GAP-018|Q12 · —|—|—|Отложено. Пакетирование контента не требуется для идентичности редакции|
|[DA12](../audit/REQUIREMENTS_TRACEABILITY.md#da12)|Рек. W|GAP-015|Q12 · —|—|—|Отложено. Конкретная СУБД и физическое размещение не заданы. Гарантия по DA08|
|[DA13](../audit/REQUIREMENTS_TRACEABILITY.md#da13)|Вопр. M|GAP-018|Q12 · Содержание редакции D15 I02 I32 G3 G8|AC12, AC14|VS3, VS5|Хранение, Повтор|
|[DA14](../audit/REQUIREMENTS_TRACEABILITY.md#da14)|Выв. M/W|GAP-006|Q06 · Завершение D01 I02 I12 I28 G5 G8|AC08, AC10, AC12|VS4, VS5|Срок, Кандидат|

### SI

|ID|Основание и объём|GAP|Предмет и контроль Stage 7–8|AC|VS|Механизм Stage 9 или граница|
|---|---|---|---|---|---|---|
|[SI01](../audit/REQUIREMENTS_TRACEABILITY.md#si01)|Согл. M|GAP-009|F2 · Q04 · Год D15 I03 G8 G9|AC01, AC10|VS1, VS5|Время|
|[SI02](../audit/REQUIREMENTS_TRACEABILITY.md#si02)|Согл. M/W|GAP-010|Q09 · Момент эффекта I28 G2 G8|AC10|VS3, VS5|Время, Порядок, Срок|
|[SI03](../audit/REQUIREMENTS_TRACEABILITY.md#si03)|Согл. M/W|GAP-010|Q09 · Лаги I28 I32 G2 G8|AC10, AC11|VS3, VS5|Порядок|
|[SI04](../audit/REQUIREMENTS_TRACEABILITY.md#si04)|Рек. W|GAP-010|Q09 · —|—|—|Отложено. Двенадцать фаз не закреплены. Нужный порядок проверяется по SI03|
|[SI05](../audit/REQUIREMENTS_TRACEABILITY.md#si05)|Согл. M|GAP-011|F8 · Q09 · Ответ D13 I25 I28 G6 G8|AC06, AC10|VS3, VS4|Срок|
|[SI06](../audit/REQUIREMENTS_TRACEABILITY.md#si06)|Согл. M|GAP-012|F10 · Q11 · Контроль входов D16 I31 I32 G8 G9|AC09, AC11, AC12|VS2, VS5|Вход, Повтор|
|[SI07](../audit/REQUIREMENTS_TRACEABILITY.md#si07)|Рек. C|GAP-012|Q11 · Изоляция при выборе C3 I32 G9|AC11|VS5|Вход, Испытание при выборе C3|
|[SI08](../audit/REQUIREMENTS_TRACEABILITY.md#si08)|Согл. M/W|GAP-010, GAP-013, GAP-047|Q11 · Порядок D07 I19 I32 G3 G8|AC11|VS5|Порядок, Обмен, Повтор|
|[SI09](../audit/REQUIREMENTS_TRACEABILITY.md#si09)|Согл. M|GAP-025, GAP-029|Q07 · Движение D04 D05 I06 I07 I13 G1 G2 G5 I17|AC03, AC08|VS1, VS2, VS3|Обмен, Пакет, Кандидат|
|[SI10](../audit/REQUIREMENTS_TRACEABILITY.md#si10)|Согл. M|GAP-032|Q07 · Деньги D06 D09 I14 I15 I21 G1 G3 G4 I16 G5 G8|AC05, AC08|VS1, VS3, VS4|Порядок, Обмен, Кандидат|
|[SI11](../audit/REQUIREMENTS_TRACEABILITY.md#si11)|Выв. M|GAP-022|Q06 · Состав D03 I09 G5 D02|AC03, AC08|VS2|Пакет, Кандидат|
|[SI12](../audit/REQUIREMENTS_TRACEABILITY.md#si12)|Вопр. M|GAP-009, GAP-010|F2 · Q09 · Видимость D06 I03 I15 I28 G3 G8 I16 G5|AC01, AC10|VS1, VS5|Порядок|
|[SI13](../audit/REQUIREMENTS_TRACEABILITY.md#si13)|Вопр. W|GAP-031|Q05 · —|—|—|Отложено. Длительность и доходность старого похода открыты только при требовании совместимости|
|[SI14](../audit/REQUIREMENTS_TRACEABILITY.md#si14)|Вопр. M|GAP-008|Q10 · Отказ I31 G8|AC09|VS1, VS5|Кандидат, Хранение|
|[SI15](../audit/REQUIREMENTS_TRACEABILITY.md#si15)|Вопр. M|GAP-025, GAP-032, GAP-046|Q07 · Округление D02 D07 D09 I13 I19 I21 G3 G4 G5 G9 D16 I09|AC08, AC17|VS1, VS5|Обмен, Пакет|

### AI

|ID|Основание и объём|GAP|Предмет и контроль Stage 7–8|AC|VS|Механизм Stage 9 или граница|
|---|---|---|---|---|---|---|
|[AI01](../audit/REQUIREMENTS_TRACEABILITY.md#ai01)|Согл. M/W|GAP-042|F9 · Q13 · Выбор D06 D12 I29 G7 D04 D05|AC07|VS2, VS4|Сведения|
|[AI02](../audit/REQUIREMENTS_TRACEABILITY.md#ai02)|Согл. M|GAP-042, GAP-041|Q13 · Наблюдение I04 I29 G7 D16|AC07, AC14|VS2, VS4|Сведения|
|[AI03](../audit/REQUIREMENTS_TRACEABILITY.md#ai03)|Согл. M|GAP-042|Q04 · Без сети D16 I32 G7 G8 G9|AC13|VS5|Клиент, Повтор, Испытание|
|[AI04](../audit/REQUIREMENTS_TRACEABILITY.md#ai04)|Рек. W|GAP-042|Q17 · —|—|—|Отложено. Комбинация Utility AI и планирования не требуется для местного выбора|
|[AI05](../audit/REQUIREMENTS_TRACEABILITY.md#ai05)|Согл. M/W|GAP-043, GAP-007|Q08 · Реакция D13 I10 I25 G5 G6|AC03, AC06|VS2, VS4|Управление, Сведения|
|[AI06](../audit/REQUIREMENTS_TRACEABILITY.md#ai06)|Согл. W|GAP-043|Q17 · —|—|—|Отложено. Проверка ответов модели при интеграции. Заявки локальных акторов уже по AI02|
|[AI07](../audit/REQUIREMENTS_TRACEABILITY.md#ai07)|Согл. W|GAP-016, GAP-043|Q17 · —|—|—|Отложено. Запись ответов модели при её появлении. Прочие входы по DA10|
|[AI08](../audit/REQUIREMENTS_TRACEABILITY.md#ai08)|Согл. W|GAP-043|Q17 · —|—|—|Отложено. Поставщики и контроль расходов требуют внешнего сценария|
|[AI09](../audit/REQUIREMENTS_TRACEABILITY.md#ai09)|Рек. W|GAP-043, GAP-044|Q17 · —|—|—|Отложено. Кандидаты моделей и параметры API не утверждены, проверить отдельно|
|[AI10](../audit/REQUIREMENTS_TRACEABILITY.md#ai10)|Согл. M|GAP-051|Q14 · Изоляция средств I32 G9|AC13|VS5|Клиент, Испытание, Организация|
|[AI11](../audit/REQUIREMENTS_TRACEABILITY.md#ai11)|Согл. M|GAP-042|F9 · Q04 · Самостоятельность D04 D12 I29 G7|AC07|VS2, VS4|Сведения|

### KE

|ID|Основание и объём|GAP|Предмет и контроль Stage 7–8|AC|VS|Механизм Stage 9 или граница|
|---|---|---|---|---|---|---|
|[KE01](../audit/REQUIREMENTS_TRACEABILITY.md#ke01)|Согл. W|GAP-044|Q17 · —|—|—|Отложено. Разбор корпуса по механизмам и источникам после выбора задачи|
|[KE02](../audit/REQUIREMENTS_TRACEABILITY.md#ke02)|Согл. W|GAP-044, GAP-041|Q17 · —|—|—|Отложено. Внешние знания отдельно от мира при подключении корпуса. Локальные сведения по DA05|
|[KE03](../audit/REQUIREMENTS_TRACEABILITY.md#ke03)|Согл. W|GAP-045|Q17 · —|—|—|Отложено. Отбор контекста при появлении внешнего потребителя|
|[KE04](../audit/REQUIREMENTS_TRACEABILITY.md#ke04)|Рек. W|GAP-045|Q17 · —|—|—|Отложено. Способ поиска и хранилище зависят от проверенного корпуса|
|[KE05](../audit/REQUIREMENTS_TRACEABILITY.md#ke05)|Выв. W|GAP-044, GAP-045|Q17 · —|—|—|Отложено. Адресация утверждений требует размеченных источников|

### TE

|ID|Основание и объём|GAP|Предмет и контроль Stage 7–8|AC|VS|Механизм Stage 9 или граница|
|---|---|---|---|---|---|---|
|[TE01](../audit/REQUIREMENTS_TRACEABILITY.md#te01)|Согл. M|GAP-049|Q15 · Набор свидетельств I31 I32 G8 G9|AC15, AC16|VS1, VS5|Испытание|
|[TE02](../audit/REQUIREMENTS_TRACEABILITY.md#te02)|Согл. M|GAP-049|Q12 · Сверка D16 I02 I07 I09 I14 I31 G5 G8|AC08, AC09, AC12|VS1, VS5|Кандидат, Хранение, Испытание|
|[TE03](../audit/REQUIREMENTS_TRACEABILITY.md#te03)|Согл. M|GAP-049|Q11 · Повтор D16 I32 G8 G9|AC11, AC13, AC15|VS5|Повтор, Испытание|
|[TE04](../audit/REQUIREMENTS_TRACEABILITY.md#te04)|Согл. M|GAP-046, GAP-050|Q15 · Измерения H1 I32 G9|AC16, AC17|VS5|Испытание, Гипотеза|
|[TE05](../audit/REQUIREMENTS_TRACEABILITY.md#te05)|Согл. M|GAP-050|Q15 · Изоляция диагностики I29 I32 G7 G8 G9|AC11, AC15, AC17|VS1, VS5|Сведения, Повтор, Испытание|
|[TE06](../audit/REQUIREMENTS_TRACEABILITY.md#te06)|Выв. M|GAP-049, GAP-053|Q14 · Конечный запуск I03 I32 G7 G9|AC13, AC15|VS1, VS5|Клиент, Испытание|

### WF

|ID|Основание и объём|GAP|Предмет и контроль Stage 7–8|AC|VS|Механизм Stage 9 или граница|
|---|---|---|---|---|---|---|
|[WF01](../audit/REQUIREMENTS_TRACEABILITY.md#wf01)|Согл. M/W|GAP-051|Q01 · Границы полномочий Stage 4|—|—|Организация|
|[WF02](../audit/REQUIREMENTS_TRACEABILITY.md#wf02)|Согл. M|GAP-051|Q14 · Контекст срезов|—|—|Организация|
|[WF03](../audit/REQUIREMENTS_TRACEABILITY.md#wf03)|Рек. M|GAP-001|Q01 · Показ связей D15 I27 G1 G9|AC01, AC02|VS1, VS5|Испытание, Организация|
|[WF04](../audit/REQUIREMENTS_TRACEABILITY.md#wf04)|Вопр. M|GAP-051|Q14 · Проверка средств|—|—|Организация|
|[WF05](../audit/REQUIREMENTS_TRACEABILITY.md#wf05)|Рек. W|GAP-051|Q14 · —|—|—|Отложено. Список библиотек и CI не является обязательным набором|
|[WF06](../audit/REQUIREMENTS_TRACEABILITY.md#wf06)|Рек. W|GAP-004|Q10 · —|—|—|Отложено. Физическая раскладка каталогов не определяет границы|
|[WF07](../audit/REQUIREMENTS_TRACEABILITY.md#wf07)|Согл. M|GAP-051, GAP-052|Q14 · Предпосылки реализации|—|—|Организация|
|[WF08](../audit/REQUIREMENTS_TRACEABILITY.md#wf08)|Выв. M|GAP-052|Q05 · Сравнение пути D08 D16 I14 I24 I31 G1 G2 G8|AC09, AC12|VS1, VS3, VS5|Испытание, Организация|

## Как перепроверить

Взять первые столбцы таблиц требований по группам FR, DR, AR, NF, DA, SI, AI, KE, TE, WF. Сравнить множества и число строк. Извлечь только столбец GAP каждой строки и сопоставить пары с вводной строкой каждой карточки GAP. По ключу сверить основание и приоритет, Q, AC, VS и предметные D/I/G с предшествующими матрицами. Для связей AC–G отдельно раскрыть включительные диапазоны §13 MVP.

Результат сверки документации — 135 уникальных строк, 165 пар, 54 GAP. Распределение 52 M, 33 M/W, 1 C, 49 W. Из 85 обязательных или частично обязательных строк 81 имеет AC и VS. Указатель приёмки содержит 18 AC и 62 пары AC–G. Нужные исполняемые свидетельства перечислены в [передаче Stage 11](TESTING_STRATEGY_HANDOFF.md).
