---
title: Euforia — трассировка требований MVP
status: Approved
stage: 4
version: "1.0"
---

# Euforia · Трассировка требований MVP

**Approved · утверждённая базовая версия · 1.0 · 14.12.2026.** Основание — [решение владельца на Stage 4](MVP_DECISION_LOG.md#owner). Статус относится к спецификации. Реализация, баланс и гипотезы требуют проверки.

[Спецификация](MVP_SCOPE.md#features) · [Критерии](MVP_SCOPE.md#acceptance) · [Сценарии](MVP_GAMEPLAY_SCENARIOS.md#cases) · [Срезы](MVP_VERTICAL_SLICES.md#deps) · [Вопросы](MVP_OPEN_QUESTIONS.md)

## Правила чтения

Единица учёта — строка [исходной матрицы](../audit/REQUIREMENTS_TRACEABILITY.md). Сохранены 135 ID и 165 связей с 54 [карточками GAP](../audit/GAP_ANALYSIS.md#register). Ссылка требования ведёт к первичному разделу, формулировке и свидетельствам через его исходную строку. Отдельные вопросы проектирования могут связывать дополнительные разрывы. Новые связи не подменяют исходные пары.

- **Согл.** — Agreed Decision, **Рек.** — Preliminary Recommendation, **Вопр.** — Open Question, **Выв.** — Inferred Requirement. Это статус основания из Stage 1. Во всех строках приоритет и граница относятся к утверждённому MVP 1.0. Статусы реализации и GAP остаются в источниках без изменения.
- **M** — Must Have в указанных пределах, **M/W** — обязательная часть и явно отложенный остаток, **S** — Should Have, **C** — Could Have, **W** — Won't Have in MVP. Для предварительного средства W означает отсутствие обязательства выбрать именно его. Для вопроса M нужно определить и проверить ответ к указанному в Q этапу.
- В основной таблице 52 строки M, 33 M/W, 1 C и 49 W. Это распределение решений по объёму. Оно не измеряет долю реализованного продукта. Общая карточка GAP может относиться и к включённой, и к отложенной части.
- **AC и VS** — проверки включённой части и опорные срезы. Из AC можно перейти к сценариям G по указателю в [§13](MVP_SCOPE.md#acceptance). VS5 повторяет проверки всего состава. Прочерк у W исключает искусственные критерии для отложенных задач. У организационных требований без игрового среза свидетельства перечислены [отдельно](#workflow). **Q** — основная развилка и момент решения. Для W вопрос указывает условие возврата к теме.
- Обозначения [F1–F10](MVP_SCOPE.md#features) используются для игровых возможностей. Для технических требований в колонке границы приведено проверяемое свойство из [§9](MVP_SCOPE.md#architecture) или [§12](MVP_SCOPE.md#nfr).

[FR](#fr) · [DR](#dr) · [AR](#ar) · [NF](#nf) · [DA](#da) · [SI](#si) · [AI](#ai) · [KE](#ke) · [TE](#te) · [WF](#wf) · [Дополнения](#extras) · [Решения и поправки](#findings)

<a id="fr"></a>
## Кампания и управление

|Требование|Статус источника|Gap из Stage 1|Приоритет|Возможность и граница|Приёмка|Срез|Вопрос|
|---|---|---|---|---|---|---|---|
|[FR01](../audit/REQUIREMENTS_TRACEABILITY.md#fr01)|Согл.|[GAP-001](../audit/GAP_ANALYSIS.md#gap-001), [GAP-002](../audit/GAP_ANALYSIS.md#gap-002)|M/W|F1. Средневековый старт и развитие по условиям. Столетия и смена укладов позже|[AC01](MVP_SCOPE.md#ac01), [AC02](MVP_SCOPE.md#ac02)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q01](MVP_OPEN_QUESTIONS.md#q01)|
|[FR02](../audit/REQUIREMENTS_TRACEABILITY.md#fr02)|Согл.|[GAP-002](../audit/GAP_ANALYSIS.md#gap-002), [GAP-035](../audit/GAP_ANALYSIS.md#gap-035)|M|F8. Мандат короны, граница полномочий совета|[AC06](MVP_SCOPE.md#ac06)|[VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q02](MVP_OPEN_QUESTIONS.md#q02)|
|[FR03](../audit/REQUIREMENTS_TRACEABILITY.md#fr03)|Согл.|[GAP-002](../audit/GAP_ANALYSIS.md#gap-002)|M/W|F1. Преемник сохраняет страну. Объединение и распад позже|[AC01](MVP_SCOPE.md#ac01), [AC06](MVP_SCOPE.md#ac06)|[VS4](MVP_VERTICAL_SLICES.md#vs4), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q02](MVP_OPEN_QUESTIONS.md#q02)|
|[FR04](../audit/REQUIREMENTS_TRACEABILITY.md#fr04)|Согл.|[GAP-002](../audit/GAP_ANALYSIS.md#gap-002)|W|Другие игровые роли требуют новых мандатов|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[FR05](../audit/REQUIREMENTS_TRACEABILITY.md#fr05)|Согл.|[GAP-001](../audit/GAP_ANALYSIS.md#gap-001), [GAP-002](../audit/GAP_ANALYSIS.md#gap-002)|M/W|F1. Срок и составной итог. Свободный режим и достижения позже|[AC01](MVP_SCOPE.md#ac01), [AC18](MVP_SCOPE.md#ac18)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q01](MVP_OPEN_QUESTIONS.md#q01)|
|[FR06](../audit/REQUIREMENTS_TRACEABILITY.md#fr06)|Согл.|[GAP-003](../audit/GAP_ANALYSIS.md#gap-003), [GAP-009](../audit/GAP_ANALYSIS.md#gap-009)|M/W|F2. Год и остановка в окне решения. Скорости и подгодовое вмешательство позже|[AC01](MVP_SCOPE.md#ac01), [AC10](MVP_SCOPE.md#ac10)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q04](MVP_OPEN_QUESTIONS.md#q04)|
|[FR07](../audit/REQUIREMENTS_TRACEABILITY.md#fr07)|Согл.|[GAP-003](../audit/GAP_ANALYSIS.md#gap-003), [GAP-011](../audit/GAP_ANALYSIS.md#gap-011)|M/W|F2. Напоминание, пропуск, сообщение и автоответ совета. Гибкие настройки позже|[AC06](MVP_SCOPE.md#ac06), [AC10](MVP_SCOPE.md#ac10)|[VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q04](MVP_OPEN_QUESTIONS.md#q04)|
|[FR08](../audit/REQUIREMENTS_TRACEABILITY.md#fr08)|Согл.|[GAP-019](../audit/GAP_ANALYSIS.md#gap-019)|W|Географическая карта ждёт пространственного клиента|—|—|[Q16](MVP_OPEN_QUESTIONS.md#q16)|
|[FR09](../audit/REQUIREMENTS_TRACEABILITY.md#fr09)|Согл.|[GAP-018](../audit/GAP_ANALYSIS.md#gap-018)|M/W|F1. Один заданный старт. Исторический каталог, генератор и редактор позже|[AC01](MVP_SCOPE.md#ac01), [AC14](MVP_SCOPE.md#ac14)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q01](MVP_OPEN_QUESTIONS.md#q01)|
|[FR10](../audit/REQUIREMENTS_TRACEABILITY.md#fr10)|Вопр.|[GAP-001](../audit/GAP_ANALYSIS.md#gap-001)|M|F1. Три достижимых исхода, выигранный кризис и две строгие пары G9|[AC01](MVP_SCOPE.md#ac01), [AC02](MVP_SCOPE.md#ac02), [AC18](MVP_SCOPE.md#ac18)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q01](MVP_OPEN_QUESTIONS.md#q01)|

<a id="dr"></a>
## Предметные области

|Требование|Статус источника|Gap из Stage 1|Приоритет|Возможность и граница|Приёмка|Срез|Вопрос|
|---|---|---|---|---|---|---|---|
|[DR01](../audit/REQUIREMENTS_TRACEABILITY.md#dr01)|Согл.|[GAP-019](../audit/GAP_ANALYSIS.md#gap-019)|M/W|F5. Два узла с ресурсами и связью. Геометрия и отдельные водные объекты позже|[AC04](MVP_SCOPE.md#ac04)|[VS3](MVP_VERTICAL_SLICES.md#vs3)|[Q01](MVP_OPEN_QUESTIONS.md#q01)|
|[DR02](../audit/REQUIREMENTS_TRACEABILITY.md#dr02)|Согл.|[GAP-020](../audit/GAP_ANALYSIS.md#gap-020)|M/W|F4. Постоянный фон и годовая погода. Накопление экологических изменений позже|[AC03](MVP_SCOPE.md#ac03)|[VS2](MVP_VERTICAL_SLICES.md#vs2)|[Q03](MVP_OPEN_QUESTIONS.md#q03)|
|[DR03](../audit/REQUIREMENTS_TRACEABILITY.md#dr03)|Согл.|[GAP-021](../audit/GAP_ANALYSIS.md#gap-021)|M/W|F7. Общая мощность, сезонное ограничение, износ, оплата до торгов и места в t+1. Эволюция транспорта позже|[AC04](MVP_SCOPE.md#ac04), [AC10](MVP_SCOPE.md#ac10)|[VS3](MVP_VERTICAL_SLICES.md#vs3)|[Q03](MVP_OPEN_QUESTIONS.md#q03)|
|[DR04](../audit/REQUIREMENTS_TRACEABILITY.md#dr04)|Согл.|[GAP-021](../audit/GAP_ANALYSIS.md#gap-021)|W|Поселения и урбанизация требуют модели услуг и миграции|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR05](../audit/REQUIREMENTS_TRACEABILITY.md#dr05)|Согл.|[GAP-020](../audit/GAP_ANALYSIS.md#gap-020)|W|Система катастроф и спасения ждёт модели риска. В F7 только ограничение пути|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR06](../audit/REQUIREMENTS_TRACEABILITY.md#dr06)|Согл.|[GAP-025](../audit/GAP_ANALYSIS.md#gap-025), [GAP-031](../audit/GAP_ANALYSIS.md#gap-031)|M|F5. Два товара, местные остатки и перевозки с защитой денег по N01|[AC04](MVP_SCOPE.md#ac04), [AC08](MVP_SCOPE.md#ac08)|[VS3](MVP_VERTICAL_SLICES.md#vs3)|[Q03](MVP_OPEN_QUESTIONS.md#q03)|
|[DR07](../audit/REQUIREMENTS_TRACEABILITY.md#dr07)|Согл.|[GAP-028](../audit/GAP_ANALYSIS.md#gap-028), [GAP-048](../audit/GAP_ANALYSIS.md#gap-048)|M/W|F4. Мелкое производство агрегировано. Крупные активы и переходы детализации позже|[AC03](MVP_SCOPE.md#ac03), [AC08](MVP_SCOPE.md#ac08)|[VS2](MVP_VERTICAL_SLICES.md#vs2)|[Q06](MVP_OPEN_QUESTIONS.md#q06)|
|[DR08](../audit/REQUIREMENTS_TRACEABILITY.md#dr08)|Согл.|[GAP-026](../audit/GAP_ANALYSIS.md#gap-026)|M/W|F6. Хозяйства отличны от групп, при сделке меняется держатель товара, неактивный держатель сохраняет имущество. Передача предприятий позже|[AC08](MVP_SCOPE.md#ac08), [AC14](MVP_SCOPE.md#ac14)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS2](MVP_VERTICAL_SLICES.md#vs2)|[Q06](MVP_OPEN_QUESTIONS.md#q06)|
|[DR09](../audit/REQUIREMENTS_TRACEABILITY.md#dr09)|Согл.|[GAP-026](../audit/GAP_ANALYSIS.md#gap-026), [GAP-032](../audit/GAP_ANALYSIS.md#gap-032)|W|Прибыль, выплаты и реинвестиции требуют финансов предприятия. Учитывается лишь выручка F6|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR10](../audit/REQUIREMENTS_TRACEABILITY.md#dr10)|Согл.|[GAP-027](../audit/GAP_ANALYSIS.md#gap-027)|M/W|F3. Предел труда и конкуренция работ. Найм, квалификация и зарплаты позже|[AC03](MVP_SCOPE.md#ac03), [AC08](MVP_SCOPE.md#ac08)|[VS2](MVP_VERTICAL_SLICES.md#vs2), [VS3](MVP_VERTICAL_SLICES.md#vs3)|[Q06](MVP_OPEN_QUESTIONS.md#q06)|
|[DR11](../audit/REQUIREMENTS_TRACEABILITY.md#dr11)|Согл.|[GAP-028](../audit/GAP_ANALYSIS.md#gap-028)|M/W|F4. Земля, община, посев и урожай раздельны, возврат к посеву по N06. Иные отрасли и ирригация позже|[AC03](MVP_SCOPE.md#ac03)|[VS2](MVP_VERTICAL_SLICES.md#vs2)|[Q07](MVP_OPEN_QUESTIONS.md#q07)|
|[DR12](../audit/REQUIREMENTS_TRACEABILITY.md#dr12)|Согл.|[GAP-028](../audit/GAP_ANALYSIS.md#gap-028)|W|Промышленность и энергетика требуют цепочек ресурсов и мощностей|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR13](../audit/REQUIREMENTS_TRACEABILITY.md#dr13)|Согл.|[GAP-033](../audit/GAP_ANALYSIS.md#gap-033)|M/W|F6. Сбор с продаж и сопротивление. Много видов налогов и долг по ним позже|[AC05](MVP_SCOPE.md#ac05), [AC06](MVP_SCOPE.md#ac06)|[VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q08](MVP_OPEN_QUESTIONS.md#q08)|
|[DR14](../audit/REQUIREMENTS_TRACEABILITY.md#dr14)|Согл.|[GAP-033](../audit/GAP_ANALYSIS.md#gap-033)|M/W|F6. Государственная казна отделена от частных средств. Личный и местные бюджеты позже|[AC05](MVP_SCOPE.md#ac05), [AC08](MVP_SCOPE.md#ac08)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q03](MVP_OPEN_QUESTIONS.md#q03)|
|[DR15](../audit/REQUIREMENTS_TRACEABILITY.md#dr15)|Согл.|[GAP-034](../audit/GAP_ANALYSIS.md#gap-034)|W|Кредит, разные валюты и эмиссия требуют обязательств. В F6 одна закрытая денежная масса|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR16](../audit/REQUIREMENTS_TRACEABILITY.md#dr16)|Согл.|[GAP-034](../audit/GAP_ANALYSIS.md#gap-034)|W|Банки и рынки капитала зависят от долга и прав собственности|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR17](../audit/REQUIREMENTS_TRACEABILITY.md#dr17)|Согл.|[GAP-031](../audit/GAP_ANALYSIS.md#gap-031)|W|Нет внешней страны для импорта или эмбарго. Предел внутреннего обмена задан DR06|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR18](../audit/REQUIREMENTS_TRACEABILITY.md#dr18)|Согл.|[GAP-022](../audit/GAP_ANALYSIS.md#gap-022)|M/W|F3. Провинция, группа, рождения и смерти. Возраст, пол, семьи и мобильность позже|[AC03](MVP_SCOPE.md#ac03), [AC08](MVP_SCOPE.md#ac08)|[VS2](MVP_VERTICAL_SLICES.md#vs2)|[Q06](MVP_OPEN_QUESTIONS.md#q06)|
|[DR19](../audit/REQUIREMENTS_TRACEABILITY.md#dr19)|Согл.|[GAP-023](../audit/GAP_ANALYSIS.md#gap-023)|M/W|F3. Положение, труд, средства, поток дохода и нужда различны. Сложные предпочтения позже|[AC05](MVP_SCOPE.md#ac05), [AC06](MVP_SCOPE.md#ac06)|[VS2](MVP_VERTICAL_SLICES.md#vs2), [VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q06](MVP_OPEN_QUESTIONS.md#q06)|
|[DR20](../audit/REQUIREMENTS_TRACEABILITY.md#dr20)|Согл.|[GAP-024](../audit/GAP_ANALYSIS.md#gap-024)|W|Семьи, династии и наследование требуют отдельных прав. В F1 только смена носителя власти|—|—|[Q02](MVP_OPEN_QUESTIONS.md#q02)|
|[DR21](../audit/REQUIREMENTS_TRACEABILITY.md#dr21)|Согл.|[GAP-022](../audit/GAP_ANALYSIS.md#gap-022)|W|Миграция потребует переноса людей между местами и пересчёта труда|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR22](../audit/REQUIREMENTS_TRACEABILITY.md#dr22)|Согл.|[GAP-024](../audit/GAP_ANALYSIS.md#gap-024), [GAP-048](../audit/GAP_ANALYSIS.md#gap-048)|W|Биографии и выделение лиц ждут сверки с агрегатами. Мандат не добавляет жителей|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR23](../audit/REQUIREMENTS_TRACEABILITY.md#dr23)|Согл.|[GAP-054](../audit/GAP_ANALYSIS.md#gap-054)|W|Здравоохранение и образование требуют поставщиков услуг и охвата|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR24](../audit/REQUIREMENTS_TRACEABILITY.md#dr24)|Согл.|[GAP-023](../audit/GAP_ANALYSIS.md#gap-023)|W|Религия требует отдельных общин, веры и организаций|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR25](../audit/REQUIREMENTS_TRACEABILITY.md#dr25)|Согл.|[GAP-023](../audit/GAP_ANALYSIS.md#gap-023)|W|Культура и идентичности зависят от самостоятельных признаков и каналов|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR26](../audit/REQUIREMENTS_TRACEABILITY.md#dr26)|Согл.|[GAP-054](../audit/GAP_ANALYSIS.md#gap-054)|M/W|F6. Оплаченная закупка остатка после частных торгов. Страхование, фонды и прочие программы позже|[AC02](MVP_SCOPE.md#ac02), [AC05](MVP_SCOPE.md#ac05), [AC08](MVP_SCOPE.md#ac08)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS3](MVP_VERTICAL_SLICES.md#vs3), [VS4](MVP_VERTICAL_SLICES.md#vs4), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q03](MVP_OPEN_QUESTIONS.md#q03)|
|[DR27](../audit/REQUIREMENTS_TRACEABILITY.md#dr27)|Согл.|[GAP-054](../audit/GAP_ANALYSIS.md#gap-054)|W|Правопорядок и преступность требуют права и доверия к институтам|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR28](../audit/REQUIREMENTS_TRACEABILITY.md#dr28)|Согл.|[GAP-035](../audit/GAP_ANALYSIS.md#gap-035)|M/W|F8. Раздельные инициатива, согласие, блокировка и исполнение. Реорганизация позже|[AC06](MVP_SCOPE.md#ac06)|[VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q08](MVP_OPEN_QUESTIONS.md#q08)|
|[DR29](../audit/REQUIREMENTS_TRACEABILITY.md#dr29)|Согл.|[GAP-037](../audit/GAP_ANALYSIS.md#gap-037)|M/W|F8. Различимы мандат, реальный сбор и признание по группам. Другие способы передачи власти позже|[AC01](MVP_SCOPE.md#ac01), [AC06](MVP_SCOPE.md#ac06)|[VS4](MVP_VERTICAL_SLICES.md#vs4), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q02](MVP_OPEN_QUESTIONS.md#q02)|
|[DR30](../audit/REQUIREMENTS_TRACEABILITY.md#dr30)|Согл.|[GAP-035](../audit/GAP_ANALYSIS.md#gap-035), [GAP-037](../audit/GAP_ANALYSIS.md#gap-037)|W|Длительные реформы, ведомства и коррупция требуют новых стадий. Годовая уступка их не реализует|—|—|[Q08](MVP_OPEN_QUESTIONS.md#q08)|
|[DR31](../audit/REQUIREMENTS_TRACEABILITY.md#dr31)|Согл.|[GAP-036](../audit/GAP_ANALYSIS.md#gap-036)|M/W|F8. Источник, адресат и истечение льготы, повторная проверка прав в G4/G6. Конфликты норм и суды позже|[AC05](MVP_SCOPE.md#ac05), [AC06](MVP_SCOPE.md#ac06)|[VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q08](MVP_OPEN_QUESTIONS.md#q08)|
|[DR32](../audit/REQUIREMENTS_TRACEABILITY.md#dr32)|Согл.|[GAP-035](../audit/GAP_ANALYSIS.md#gap-035)|W|Делегирование регионам зависит от новых бюджетов и прав|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR33](../audit/REQUIREMENTS_TRACEABILITY.md#dr33)|Согл.|[GAP-037](../audit/GAP_ANALYSIS.md#gap-037)|W|Организации и выборы потребуют представительства и членства|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR34](../audit/REQUIREMENTS_TRACEABILITY.md#dr34)|Согл.|[GAP-037](../audit/GAP_ANALYSIS.md#gap-037)|M/W|F8. Групповое признание, ответ отдельно от льготы, протест по N03. Индивидуальные движения позже|[AC06](MVP_SCOPE.md#ac06)|[VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q08](MVP_OPEN_QUESTIONS.md#q08)|
|[DR35](../audit/REQUIREMENTS_TRACEABILITY.md#dr35)|Согл.|[GAP-037](../audit/GAP_ANALYSIS.md#gap-037)|W|Динамические идеологии требуют самостоятельной модели предпочтений|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR36](../audit/REQUIREMENTS_TRACEABILITY.md#dr36)|Согл.|[GAP-038](../audit/GAP_ANALYSIS.md#gap-038)|W|Разделение технологии, знания и внедрения нужно для будущих исследований|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR37](../audit/REQUIREMENTS_TRACEABILITY.md#dr37)|Согл.|[GAP-038](../audit/GAP_ANALYSIS.md#gap-038)|W|Открытия и трансфер зависят от держателей знаний и проектов|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR38](../audit/REQUIREMENTS_TRACEABILITY.md#dr38)|Согл.|[GAP-038](../audit/GAP_ANALYSIS.md#gap-038)|W|Эффекты освоения войдут вместе с принимающими производствами|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR39](../audit/REQUIREMENTS_TRACEABILITY.md#dr39)|Согл.|[GAP-039](../audit/GAP_ANALYSIS.md#gap-039)|W|Дипломатия и колонизация требуют других субъектов и территориальных прав|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR40](../audit/REQUIREMENTS_TRACEABILITY.md#dr40)|Согл.|[GAP-040](../audit/GAP_ANALYSIS.md#gap-040)|W|Военная область требует дополнительного учёта людей и снабжения|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR41](../audit/REQUIREMENTS_TRACEABILITY.md#dr41)|Рек.|[GAP-040](../audit/GAP_ANALYSIS.md#gap-040)|W|Предварительная классификация военных объектов не нужна до DR40|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR42](../audit/REQUIREMENTS_TRACEABILITY.md#dr42)|Согл.|[GAP-041](../audit/GAP_ANALYSIS.md#gap-041)|W|Разведка требует противостоящих субъектов. Ограничение сведений уже в DA05|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR43](../audit/REQUIREMENTS_TRACEABILITY.md#dr43)|Согл.|[GAP-041](../audit/GAP_ANALYSIS.md#gap-041)|W|Связь и СМИ потребуют самостоятельного распространения сообщений|—|—|[Q18](MVP_OPEN_QUESTIONS.md#q18)|
|[DR44](../audit/REQUIREMENTS_TRACEABILITY.md#dr44)|Согл.|[GAP-030](../audit/GAP_ANALYSIS.md#gap-030)|M|F5. Цена продавца сейчас, гипотеза N02 по нужде и остатку на следующий год|[AC04](MVP_SCOPE.md#ac04)|[VS2](MVP_VERTICAL_SLICES.md#vs2), [VS3](MVP_VERTICAL_SLICES.md#vs3)|[Q09](MVP_OPEN_QUESTIONS.md#q09)|
|[DR45](../audit/REQUIREMENTS_TRACEABILITY.md#dr45)|Согл.|[GAP-029](../audit/GAP_ANALYSIS.md#gap-029)|M|F3. Выдача и списание реально потреблённого различаются|[AC03](MVP_SCOPE.md#ac03), [AC08](MVP_SCOPE.md#ac08)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS2](MVP_VERTICAL_SLICES.md#vs2)|[Q07](MVP_OPEN_QUESTIONS.md#q07)|

<a id="ar"></a>
## Архитектурные принципы

|Требование|Статус источника|Gap из Stage 1|Приоритет|Возможность и граница|Приёмка|Срез|Вопрос|
|---|---|---|---|---|---|---|---|
|[AR01](../audit/REQUIREMENTS_TRACEABILITY.md#ar01)|Согл.|[GAP-004](../audit/GAP_ANALYSIS.md#gap-004)|M|Python и модульный монолит с независимыми границами|[AC14](MVP_SCOPE.md#ac14)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q10](MVP_OPEN_QUESTIONS.md#q10)|
|[AR02](../audit/REQUIREMENTS_TRACEABILITY.md#ar02)|Согл.|[GAP-004](../audit/GAP_ANALYSIS.md#gap-004)|M|Разделение прикладных действий, домена, симуляции, адаптеров и контента|[AC14](MVP_SCOPE.md#ac14)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q10](MVP_OPEN_QUESTIONS.md#q10)|
|[AR03](../audit/REQUIREMENTS_TRACEABILITY.md#ar03)|Согл.|[GAP-004](../audit/GAP_ANALYSIS.md#gap-004), [GAP-053](../audit/GAP_ANALYSIS.md#gap-053)|M/W|F2. CLI и прогон без экрана через внутренние контракты. Web и внешний API позже|[AC13](MVP_SCOPE.md#ac13), [AC14](MVP_SCOPE.md#ac14)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q10](MVP_OPEN_QUESTIONS.md#q10)|
|[AR04](../audit/REQUIREMENTS_TRACEABILITY.md#ar04)|Согл.|[GAP-018](../audit/GAP_ANALYSIS.md#gap-018)|M|Сценарий, ресурсы и нормы заданы проверяемыми данными|[AC14](MVP_SCOPE.md#ac14)|[VS3](MVP_VERTICAL_SLICES.md#vs3), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q12](MVP_OPEN_QUESTIONS.md#q12)|
|[AR05](../audit/REQUIREMENTS_TRACEABILITY.md#ar05)|Согл.|[GAP-047](../audit/GAP_ANALYSIS.md#gap-047)|M|Индивидуальные участники, пакетные группы и композиция по потребности|[AC14](MVP_SCOPE.md#ac14), [AC17](MVP_SCOPE.md#ac17)|[VS2](MVP_VERTICAL_SLICES.md#vs2), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q10](MVP_OPEN_QUESTIONS.md#q10)|
|[AR06](../audit/REQUIREMENTS_TRACEABILITY.md#ar06)|Рек.|[GAP-047](../audit/GAP_ANALYSIS.md#gap-047)|W|Конкретная раскладка гибридной модели по подсистемам ждёт профиля|—|—|[Q16](MVP_OPEN_QUESTIONS.md#q16)|
|[AR07](../audit/REQUIREMENTS_TRACEABILITY.md#ar07)|Согл.|[GAP-005](../audit/GAP_ANALYSIS.md#gap-005)|M|Логический мир, принадлежащие областям данные и устойчивые запросы|[AC08](MVP_SCOPE.md#ac08), [AC14](MVP_SCOPE.md#ac14)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q06](MVP_OPEN_QUESTIONS.md#q06)|
|[AR08](../audit/REQUIREMENTS_TRACEABILITY.md#ar08)|Согл.|[GAP-007](../audit/GAP_ANALYSIS.md#gap-007)|M|Намерения отделены от чтения без записи|[AC07](MVP_SCOPE.md#ac07), [AC14](MVP_SCOPE.md#ac14)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q10](MVP_OPEN_QUESTIONS.md#q10)|
|[AR09](../audit/REQUIREMENTS_TRACEABILITY.md#ar09)|Согл.|[GAP-007](../audit/GAP_ANALYSIS.md#gap-007)|M|Значимый факт отделён от ввода и доставки|[AC09](MVP_SCOPE.md#ac09)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q10](MVP_OPEN_QUESTIONS.md#q10)|
|[AR10](../audit/REQUIREMENTS_TRACEABILITY.md#ar10)|Согл.|[GAP-007](../audit/GAP_ANALYSIS.md#gap-007), [GAP-011](../audit/GAP_ANALYSIS.md#gap-011)|M|F7, F8. Условие, приоритет, год и фаза применения|[AC10](MVP_SCOPE.md#ac10)|[VS3](MVP_VERTICAL_SLICES.md#vs3), [VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q09](MVP_OPEN_QUESTIONS.md#q09)|
|[AR11](../audit/REQUIREMENTS_TRACEABILITY.md#ar11)|Согл.|[GAP-008](../audit/GAP_ANALYSIS.md#gap-008)|M|Валидация, подготовка, сверка, фиксация и публикация|[AC08](MVP_SCOPE.md#ac08), [AC09](MVP_SCOPE.md#ac09)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q10](MVP_OPEN_QUESTIONS.md#q10)|
|[AR12](../audit/REQUIREMENTS_TRACEABILITY.md#ar12)|Согл.|[GAP-008](../audit/GAP_ANALYSIS.md#gap-008), [GAP-014](../audit/GAP_ANALYSIS.md#gap-014)|M|Состояние первично. Значимые факты надёжны вместе с ним|[AC09](MVP_SCOPE.md#ac09), [AC12](MVP_SCOPE.md#ac12)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q10](MVP_OPEN_QUESTIONS.md#q10)|
|[AR13](../audit/REQUIREMENTS_TRACEABILITY.md#ar13)|Рек.|[GAP-007](../audit/GAP_ANALYSIS.md#gap-007)|W|Типизированная шина не обязательна при прямом внутреннем контракте|—|—|[Q10](MVP_OPEN_QUESTIONS.md#q10)|
|[AR14](../audit/REQUIREMENTS_TRACEABILITY.md#ar14)|Вопр.|[GAP-004](../audit/GAP_ANALYSIS.md#gap-004)|W|Внешний API ждёт второго клиента. Внутренние запросы проверяются по AR08|—|—|[Q10](MVP_OPEN_QUESTIONS.md#q10)|

<a id="nf"></a>
## Нефункциональные требования

|Требование|Статус источника|Gap из Stage 1|Приоритет|Возможность и граница|Приёмка|Срез|Вопрос|
|---|---|---|---|---|---|---|---|
|[NF01](../audit/REQUIREMENTS_TRACEABILITY.md#nf01)|Согл.|[GAP-013](../audit/GAP_ANALYSIS.md#gap-013)|M|F10. Совпадают результаты при равных условиях и входах|[AC11](MVP_SCOPE.md#ac11)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q11](MVP_OPEN_QUESTIONS.md#q11)|
|[NF02](../audit/REQUIREMENTS_TRACEABILITY.md#nf02)|Согл.|[GAP-013](../audit/GAP_ANALYSIS.md#gap-013), [GAP-047](../audit/GAP_ANALYSIS.md#gap-047)|M|Эквивалентность любых оптимизаций при прежней семантике|[AC11](MVP_SCOPE.md#ac11), [AC17](MVP_SCOPE.md#ac17)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q11](MVP_OPEN_QUESTIONS.md#q11)|
|[NF03](../audit/REQUIREMENTS_TRACEABILITY.md#nf03)|Вопр.|[GAP-048](../audit/GAP_ANALYSIS.md#gap-048)|W|Допуск иной модели нужен до смены детализации|—|—|[Q16](MVP_OPEN_QUESTIONS.md#q16)|
|[NF04](../audit/REQUIREMENTS_TRACEABILITY.md#nf04)|Согл.|[GAP-047](../audit/GAP_ANALYSIS.md#gap-047)|M|Старт с Python. Ускорители только по профилю|[AC17](MVP_SCOPE.md#ac17)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q14](MVP_OPEN_QUESTIONS.md#q14)|
|[NF05](../audit/REQUIREMENTS_TRACEABILITY.md#nf05)|Вопр.|[GAP-046](../audit/GAP_ANALYSIS.md#gap-046)|M|Проверить профиль, точность и гипотезу H1|[AC08](MVP_SCOPE.md#ac08), [AC16](MVP_SCOPE.md#ac16), [AC17](MVP_SCOPE.md#ac17)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q15](MVP_OPEN_QUESTIONS.md#q15)|
|[NF06](../audit/REQUIREMENTS_TRACEABILITY.md#nf06)|Согл.|[GAP-047](../audit/GAP_ANALYSIS.md#gap-047)|M/W|Обработка агрегатов партиями. Кэширование и пересчёт изменённого позже|[AC11](MVP_SCOPE.md#ac11), [AC14](MVP_SCOPE.md#ac14), [AC17](MVP_SCOPE.md#ac17)|[VS2](MVP_VERTICAL_SLICES.md#vs2), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q10](MVP_OPEN_QUESTIONS.md#q10)|
|[NF07](../audit/REQUIREMENTS_TRACEABILITY.md#nf07)|Вопр.|[GAP-013](../audit/GAP_ANALYSIS.md#gap-013)|M|Определить среду и сравниваемые состояния на границе года|[AC11](MVP_SCOPE.md#ac11)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q11](MVP_OPEN_QUESTIONS.md#q11)|

<a id="da"></a>
## Состояние и данные

|Требование|Статус источника|Gap из Stage 1|Приоритет|Возможность и граница|Приёмка|Срез|Вопрос|
|---|---|---|---|---|---|---|---|
|[DA01](../audit/REQUIREMENTS_TRACEABILITY.md#da01)|Согл.|[GAP-005](../audit/GAP_ANALYSIS.md#gap-005)|M|Один владелец факта и только публичное чтение|[AC08](MVP_SCOPE.md#ac08), [AC14](MVP_SCOPE.md#ac14)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q06](MVP_OPEN_QUESTIONS.md#q06)|
|[DA02](../audit/REQUIREMENTS_TRACEABILITY.md#da02)|Согл.|[GAP-014](../audit/GAP_ANALYSIS.md#gap-014)|M|Независимая история цен, остатков и голода по N05|[AC08](MVP_SCOPE.md#ac08), [AC12](MVP_SCOPE.md#ac12)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q12](MVP_OPEN_QUESTIONS.md#q12)|
|[DA03](../audit/REQUIREMENTS_TRACEABILITY.md#da03)|Согл.|[GAP-006](../audit/GAP_ANALYSIS.md#gap-006)|M|ID участника, места, операции и адресата сохраняются|[AC08](MVP_SCOPE.md#ac08), [AC12](MVP_SCOPE.md#ac12)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q06](MVP_OPEN_QUESTIONS.md#q06)|
|[DA04](../audit/REQUIREMENTS_TRACEABILITY.md#da04)|Согл.|[GAP-014](../audit/GAP_ANALYSIS.md#gap-014)|M|F10. Факты о власти и работах, агрегированные потоки по годам|[AC09](MVP_SCOPE.md#ac09), [AC12](MVP_SCOPE.md#ac12)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q12](MVP_OPEN_QUESTIONS.md#q12)|
|[DA05](../audit/REQUIREMENTS_TRACEABILITY.md#da05)|Согл.|[GAP-041](../audit/GAP_ANALYSIS.md#gap-041)|M|F9. Адресат, датированное сообщение, источник и доступная до решения оценка N04|[AC07](MVP_SCOPE.md#ac07), [AC11](MVP_SCOPE.md#ac11)|[VS2](MVP_VERTICAL_SLICES.md#vs2), [VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q13](MVP_OPEN_QUESTIONS.md#q13)|
|[DA06](../audit/REQUIREMENTS_TRACEABILITY.md#da06)|Согл.|[GAP-048](../audit/GAP_ANALYSIS.md#gap-048)|W|Сверка преобразований понадобится при смене детализации|—|—|[Q16](MVP_OPEN_QUESTIONS.md#q16)|
|[DA07](../audit/REQUIREMENTS_TRACEABILITY.md#da07)|Согл.|[GAP-018](../audit/GAP_ANALYSIS.md#gap-018)|M/W|F1. Проверяемый заданный старт без обязательного будущего. Генерация позже|[AC01](MVP_SCOPE.md#ac01), [AC14](MVP_SCOPE.md#ac14)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q12](MVP_OPEN_QUESTIONS.md#q12)|
|[DA08](../audit/REQUIREMENTS_TRACEABILITY.md#da08)|Согл.|[GAP-015](../audit/GAP_ANALYSIS.md#gap-015), [GAP-017](../audit/GAP_ANALYSIS.md#gap-017)|M|F10. Версионированное восстановление с ожиданиями|[AC12](MVP_SCOPE.md#ac12)|[VS3](MVP_VERTICAL_SLICES.md#vs3), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q12](MVP_OPEN_QUESTIONS.md#q12)|
|[DA09](../audit/REQUIREMENTS_TRACEABILITY.md#da09)|Согл.|[GAP-017](../audit/GAP_ANALYSIS.md#gap-017)|M/W|Проверка совместимости обязательна. Преобразование при втором поддерживаемом формате|[AC12](MVP_SCOPE.md#ac12)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q12](MVP_OPEN_QUESTIONS.md#q12)|
|[DA10](../audit/REQUIREMENTS_TRACEABILITY.md#da10)|Согл.|[GAP-016](../audit/GAP_ANALYSIS.md#gap-016)|M|F10. Полная упорядоченная последовательность входов своего продолжения по N07|[AC11](MVP_SCOPE.md#ac11), [AC12](MVP_SCOPE.md#ac12)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q12](MVP_OPEN_QUESTIONS.md#q12)|
|[DA11](../audit/REQUIREMENTS_TRACEABILITY.md#da11)|Рек.|[GAP-018](../audit/GAP_ANALYSIS.md#gap-018)|W|Пакетирование контента не требуется для идентичности редакции|—|—|[Q12](MVP_OPEN_QUESTIONS.md#q12)|
|[DA12](../audit/REQUIREMENTS_TRACEABILITY.md#da12)|Рек.|[GAP-015](../audit/GAP_ANALYSIS.md#gap-015)|W|Конкретная СУБД и физическое размещение не заданы. Гарантия по DA08|—|—|[Q12](MVP_OPEN_QUESTIONS.md#q12)|
|[DA13](../audit/REQUIREMENTS_TRACEABILITY.md#da13)|Вопр.|[GAP-018](../audit/GAP_ANALYSIS.md#gap-018)|M|Выбрать проверяемое представление условий и ссылок до реализации|[AC12](MVP_SCOPE.md#ac12), [AC14](MVP_SCOPE.md#ac14)|[VS3](MVP_VERTICAL_SLICES.md#vs3), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q12](MVP_OPEN_QUESTIONS.md#q12)|
|[DA14](../audit/REQUIREMENTS_TRACEABILITY.md#da14)|Выв.|[GAP-006](../audit/GAP_ANALYSIS.md#gap-006)|M/W|Не переиспользовать ID, закрывать утратившие силу ожидания. Слияния позже|[AC08](MVP_SCOPE.md#ac08), [AC10](MVP_SCOPE.md#ac10), [AC12](MVP_SCOPE.md#ac12)|[VS4](MVP_VERTICAL_SLICES.md#vs4), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q06](MVP_OPEN_QUESTIONS.md#q06)|

<a id="si"></a>
## Симуляция

|Требование|Статус источника|Gap из Stage 1|Приоритет|Возможность и граница|Приёмка|Срез|Вопрос|
|---|---|---|---|---|---|---|---|
|[SI01](../audit/REQUIREMENTS_TRACEABILITY.md#si01)|Согл.|[GAP-009](../audit/GAP_ANALYSIS.md#gap-009)|M|F2. Один период на подтверждение независимо от экрана|[AC01](MVP_SCOPE.md#ac01), [AC10](MVP_SCOPE.md#ac10)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q04](MVP_OPEN_QUESTIONS.md#q04)|
|[SI02](../audit/REQUIREMENTS_TRACEABILITY.md#si02)|Согл.|[GAP-010](../audit/GAP_ANALYSIS.md#gap-010)|M/W|Годовые и обусловленные событиями применения. Недели и месяцы позже|[AC10](MVP_SCOPE.md#ac10)|[VS3](MVP_VERTICAL_SLICES.md#vs3), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q09](MVP_OPEN_QUESTIONS.md#q09)|
|[SI03](../audit/REQUIREMENTS_TRACEABILITY.md#si03)|Согл.|[GAP-010](../audit/GAP_ANALYSIS.md#gap-010)|M/W|Последовательные фазы и очередь, явные зависимости. Полный граф позже|[AC10](MVP_SCOPE.md#ac10), [AC11](MVP_SCOPE.md#ac11)|[VS3](MVP_VERTICAL_SLICES.md#vs3), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q09](MVP_OPEN_QUESTIONS.md#q09)|
|[SI04](../audit/REQUIREMENTS_TRACEABILITY.md#si04)|Рек.|[GAP-010](../audit/GAP_ANALYSIS.md#gap-010)|W|Двенадцать фаз не закреплены. Нужный порядок проверяется по SI03|—|—|[Q09](MVP_OPEN_QUESTIONS.md#q09)|
|[SI05](../audit/REQUIREMENTS_TRACEABILITY.md#si05)|Согл.|[GAP-011](../audit/GAP_ANALYSIS.md#gap-011)|M|F8. Факт, обращение, ответ, пропуск и эффект имеют разные моменты|[AC06](MVP_SCOPE.md#ac06), [AC10](MVP_SCOPE.md#ac10)|[VS3](MVP_VERTICAL_SLICES.md#vs3), [VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q09](MVP_OPEN_QUESTIONS.md#q09)|
|[SI06](../audit/REQUIREMENTS_TRACEABILITY.md#si06)|Согл.|[GAP-012](../audit/GAP_ANALYSIS.md#gap-012)|M|F10. Подконтрольные seed и состояния всех генераторов|[AC09](MVP_SCOPE.md#ac09), [AC11](MVP_SCOPE.md#ac11), [AC12](MVP_SCOPE.md#ac12)|[VS2](MVP_VERTICAL_SLICES.md#vs2), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q11](MVP_OPEN_QUESTIONS.md#q11)|
|[SI07](../audit/REQUIREMENTS_TRACEABILITY.md#si07)|Рек.|[GAP-012](../audit/GAP_ANALYSIS.md#gap-012)|C|Независимые потоки при доказанной пользе для изоляции погоды|[AC11](MVP_SCOPE.md#ac11)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q11](MVP_OPEN_QUESTIONS.md#q11)|
|[SI08](../audit/REQUIREMENTS_TRACEABILITY.md#si08)|Согл.|[GAP-010](../audit/GAP_ANALYSIS.md#gap-010), [GAP-013](../audit/GAP_ANALYSIS.md#gap-013), [GAP-047](../audit/GAP_ANALYSIS.md#gap-047)|M/W|Детерминированный порядок фиксации обязателен. Параллельное исполнение позже|[AC11](MVP_SCOPE.md#ac11)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q11](MVP_OPEN_QUESTIONS.md#q11)|
|[SI09](../audit/REQUIREMENTS_TRACEABILITY.md#si09)|Согл.|[GAP-025](../audit/GAP_ANALYSIS.md#gap-025), [GAP-029](../audit/GAP_ANALYSIS.md#gap-029)|M|Расход входов, материалов, перенос, потребление и порча по каждому товару|[AC03](MVP_SCOPE.md#ac03), [AC08](MVP_SCOPE.md#ac08)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS2](MVP_VERTICAL_SLICES.md#vs2), [VS3](MVP_VERTICAL_SLICES.md#vs3)|[Q07](MVP_OPEN_QUESTIONS.md#q07)|
|[SI10](../audit/REQUIREMENTS_TRACEABILITY.md#si10)|Согл.|[GAP-032](../audit/GAP_ANALYSIS.md#gap-032)|M|Платежи без встречного кредита внутри стадии, постоянная денежная масса, запрет отрицательных расходов|[AC05](MVP_SCOPE.md#ac05), [AC08](MVP_SCOPE.md#ac08)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS3](MVP_VERTICAL_SLICES.md#vs3), [VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q07](MVP_OPEN_QUESTIONS.md#q07)|
|[SI11](../audit/REQUIREMENTS_TRACEABILITY.md#si11)|Выв.|[GAP-022](../audit/GAP_ANALYSIS.md#gap-022)|M|Сверка по группам, провинциям и стране без отрицательных потоков|[AC03](MVP_SCOPE.md#ac03), [AC08](MVP_SCOPE.md#ac08)|[VS2](MVP_VERTICAL_SLICES.md#vs2)|[Q06](MVP_OPEN_QUESTIONS.md#q06)|
|[SI12](../audit/REQUIREMENTS_TRACEABILITY.md#si12)|Вопр.|[GAP-009](../audit/GAP_ANALYSIS.md#gap-009), [GAP-010](../audit/GAP_ANALYSIS.md#gap-010)|M|F2. Видимое начало, срок и закрытие, без скрытого перехода|[AC01](MVP_SCOPE.md#ac01), [AC10](MVP_SCOPE.md#ac10)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q09](MVP_OPEN_QUESTIONS.md#q09)|
|[SI13](../audit/REQUIREMENTS_TRACEABILITY.md#si13)|Вопр.|[GAP-031](../audit/GAP_ANALYSIS.md#gap-031)|W|Длительность и доходность старого похода открыты только при требовании совместимости|—|—|[Q05](MVP_OPEN_QUESTIONS.md#q05)|
|[SI14](../audit/REQUIREMENTS_TRACEABILITY.md#si14)|Вопр.|[GAP-008](../audit/GAP_ANALYSIS.md#gap-008)|M|Уточнить границу отказа пакета при неделимом результате года|[AC09](MVP_SCOPE.md#ac09)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q10](MVP_OPEN_QUESTIONS.md#q10)|
|[SI15](../audit/REQUIREMENTS_TRACEABILITY.md#si15)|Вопр.|[GAP-025](../audit/GAP_ANALYSIS.md#gap-025), [GAP-032](../audit/GAP_ANALYSIS.md#gap-032), [GAP-046](../audit/GAP_ANALYSIS.md#gap-046)|M|Выбрать точность и проверять округления на контрольных расчётах|[AC08](MVP_SCOPE.md#ac08), [AC17](MVP_SCOPE.md#ac17)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q07](MVP_OPEN_QUESTIONS.md#q07)|

<a id="ai"></a>
## Автономия и LLM

|Требование|Статус источника|Gap из Stage 1|Приоритет|Возможность и граница|Приёмка|Срез|Вопрос|
|---|---|---|---|---|---|---|---|
|[AI01](../audit/REQUIREMENTS_TRACEABILITY.md#ai01)|Согл.|[GAP-042](../audit/GAP_ANALYSIS.md#gap-042)|M/W|F9. Локальные цели и правила. Стратег и эксперт позже|[AC07](MVP_SCOPE.md#ac07)|[VS2](MVP_VERTICAL_SLICES.md#vs2), [VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q13](MVP_OPEN_QUESTIONS.md#q13)|
|[AI02](../audit/REQUIREMENTS_TRACEABILITY.md#ai02)|Согл.|[GAP-042](../audit/GAP_ANALYSIS.md#gap-042), [GAP-041](../audit/GAP_ANALYSIS.md#gap-041)|M|Доступные наблюдения, проверяемая заявка и факт исполнения|[AC07](MVP_SCOPE.md#ac07), [AC14](MVP_SCOPE.md#ac14)|[VS2](MVP_VERTICAL_SLICES.md#vs2), [VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q13](MVP_OPEN_QUESTIONS.md#q13)|
|[AI03](../audit/REQUIREMENTS_TRACEABILITY.md#ai03)|Согл.|[GAP-042](../audit/GAP_ANALYSIS.md#gap-042)|M|Полная автономная партия, сохранение и повтор без LLM|[AC13](MVP_SCOPE.md#ac13)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q04](MVP_OPEN_QUESTIONS.md#q04)|
|[AI04](../audit/REQUIREMENTS_TRACEABILITY.md#ai04)|Рек.|[GAP-042](../audit/GAP_ANALYSIS.md#gap-042)|W|Комбинация Utility AI и планирования не требуется для местного выбора|—|—|[Q17](MVP_OPEN_QUESTIONS.md#q17)|
|[AI05](../audit/REQUIREMENTS_TRACEABILITY.md#ai05)|Согл.|[GAP-043](../audit/GAP_ANALYSIS.md#gap-043), [GAP-007](../audit/GAP_ANALYSIS.md#gap-007)|M/W|Системный дефицит и политические события. Предложения LLM позже|[AC03](MVP_SCOPE.md#ac03), [AC06](MVP_SCOPE.md#ac06)|[VS2](MVP_VERTICAL_SLICES.md#vs2), [VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q08](MVP_OPEN_QUESTIONS.md#q08)|
|[AI06](../audit/REQUIREMENTS_TRACEABILITY.md#ai06)|Согл.|[GAP-043](../audit/GAP_ANALYSIS.md#gap-043)|W|Проверка ответов модели при интеграции. Заявки локальных акторов уже по AI02|—|—|[Q17](MVP_OPEN_QUESTIONS.md#q17)|
|[AI07](../audit/REQUIREMENTS_TRACEABILITY.md#ai07)|Согл.|[GAP-016](../audit/GAP_ANALYSIS.md#gap-016), [GAP-043](../audit/GAP_ANALYSIS.md#gap-043)|W|Запись ответов модели при её появлении. Прочие входы по DA10|—|—|[Q17](MVP_OPEN_QUESTIONS.md#q17)|
|[AI08](../audit/REQUIREMENTS_TRACEABILITY.md#ai08)|Согл.|[GAP-043](../audit/GAP_ANALYSIS.md#gap-043)|W|Поставщики и контроль расходов требуют внешнего сценария|—|—|[Q17](MVP_OPEN_QUESTIONS.md#q17)|
|[AI09](../audit/REQUIREMENTS_TRACEABILITY.md#ai09)|Рек.|[GAP-043](../audit/GAP_ANALYSIS.md#gap-043), [GAP-044](../audit/GAP_ANALYSIS.md#gap-044)|W|Кандидаты моделей и параметры API не утверждены, проверить отдельно|—|—|[Q17](MVP_OPEN_QUESTIONS.md#q17)|
|[AI10](../audit/REQUIREMENTS_TRACEABILITY.md#ai10)|Согл.|[GAP-051](../audit/GAP_ANALYSIS.md#gap-051)|M|Инструменты разработки не становятся зависимостью игры|[AC13](MVP_SCOPE.md#ac13)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q14](MVP_OPEN_QUESTIONS.md#q14)|
|[AI11](../audit/REQUIREMENTS_TRACEABILITY.md#ai11)|Согл.|[GAP-042](../audit/GAP_ANALYSIS.md#gap-042)|M|F9. Самостоятельная покупка, удержание запаса или отказ, согласие совета|[AC07](MVP_SCOPE.md#ac07)|[VS2](MVP_VERTICAL_SLICES.md#vs2), [VS4](MVP_VERTICAL_SLICES.md#vs4)|[Q04](MVP_OPEN_QUESTIONS.md#q04)|

<a id="ke"></a>
## Внешняя база знаний

|Требование|Статус источника|Gap из Stage 1|Приоритет|Возможность и граница|Приёмка|Срез|Вопрос|
|---|---|---|---|---|---|---|---|
|[KE01](../audit/REQUIREMENTS_TRACEABILITY.md#ke01)|Согл.|[GAP-044](../audit/GAP_ANALYSIS.md#gap-044)|W|Разбор корпуса по механизмам и источникам после выбора задачи|—|—|[Q17](MVP_OPEN_QUESTIONS.md#q17)|
|[KE02](../audit/REQUIREMENTS_TRACEABILITY.md#ke02)|Согл.|[GAP-044](../audit/GAP_ANALYSIS.md#gap-044), [GAP-041](../audit/GAP_ANALYSIS.md#gap-041)|W|Внешние знания отдельно от мира при подключении корпуса. Локальные сведения по DA05|—|—|[Q17](MVP_OPEN_QUESTIONS.md#q17)|
|[KE03](../audit/REQUIREMENTS_TRACEABILITY.md#ke03)|Согл.|[GAP-045](../audit/GAP_ANALYSIS.md#gap-045)|W|Отбор контекста при появлении внешнего потребителя|—|—|[Q17](MVP_OPEN_QUESTIONS.md#q17)|
|[KE04](../audit/REQUIREMENTS_TRACEABILITY.md#ke04)|Рек.|[GAP-045](../audit/GAP_ANALYSIS.md#gap-045)|W|Способ поиска и хранилище зависят от проверенного корпуса|—|—|[Q17](MVP_OPEN_QUESTIONS.md#q17)|
|[KE05](../audit/REQUIREMENTS_TRACEABILITY.md#ke05)|Выв.|[GAP-044](../audit/GAP_ANALYSIS.md#gap-044), [GAP-045](../audit/GAP_ANALYSIS.md#gap-045)|W|Адресация утверждений требует размеченных источников|—|—|[Q17](MVP_OPEN_QUESTIONS.md#q17)|

<a id="te"></a>
## Проверки

|Требование|Статус источника|Gap из Stage 1|Приоритет|Возможность и граница|Приёмка|Срез|Вопрос|
|---|---|---|---|---|---|---|---|
|[TE01](../audit/REQUIREMENTS_TRACEABILITY.md#te01)|Согл.|[GAP-049](../audit/GAP_ANALYSIS.md#gap-049)|M|Одной конечной командой проверять автоматизируемые свойства, интеграцию, повтор и симуляцию|[AC15](MVP_SCOPE.md#ac15), [AC16](MVP_SCOPE.md#ac16)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q15](MVP_OPEN_QUESTIONS.md#q15)|
|[TE02](../audit/REQUIREMENTS_TRACEABILITY.md#te02)|Согл.|[GAP-049](../audit/GAP_ANALYSIS.md#gap-049)|M|Проверка остатков, ссылок, отказа и всех заявленных миграций|[AC08](MVP_SCOPE.md#ac08), [AC09](MVP_SCOPE.md#ac09), [AC12](MVP_SCOPE.md#ac12)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q12](MVP_OPEN_QUESTIONS.md#q12)|
|[TE03](../audit/REQUIREMENTS_TRACEABILITY.md#te03)|Согл.|[GAP-049](../audit/GAP_ANALYSIS.md#gap-049)|M|Автоматическое сравнение исходов без сети|[AC11](MVP_SCOPE.md#ac11), [AC13](MVP_SCOPE.md#ac13), [AC15](MVP_SCOPE.md#ac15)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q11](MVP_OPEN_QUESTIONS.md#q11)|
|[TE04](../audit/REQUIREMENTS_TRACEABILITY.md#te04)|Согл.|[GAP-046](../audit/GAP_ANALYSIS.md#gap-046), [GAP-050](../audit/GAP_ANALYSIS.md#gap-050)|M|Сценарный замер и профиль с фиксированными входами|[AC16](MVP_SCOPE.md#ac16), [AC17](MVP_SCOPE.md#ac17)|[VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q15](MVP_OPEN_QUESTIONS.md#q15)|
|[TE05](../audit/REQUIREMENTS_TRACEABILITY.md#te05)|Согл.|[GAP-050](../audit/GAP_ANALYSIS.md#gap-050)|M|Раздельные диагностика и сводка, локализация сбоя, метрики фаз|[AC11](MVP_SCOPE.md#ac11), [AC15](MVP_SCOPE.md#ac15), [AC17](MVP_SCOPE.md#ac17)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q15](MVP_OPEN_QUESTIONS.md#q15)|
|[TE06](../audit/REQUIREMENTS_TRACEABILITY.md#te06)|Выв.|[GAP-049](../audit/GAP_ANALYSIS.md#gap-049), [GAP-053](../audit/GAP_ANALYSIS.md#gap-053)|M|Конечный запуск без терминала в указанной среде|[AC13](MVP_SCOPE.md#ac13), [AC15](MVP_SCOPE.md#ac15)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q14](MVP_OPEN_QUESTIONS.md#q14)|

<a id="wf"></a>
## Процесс проектирования

|Требование|Статус источника|Gap из Stage 1|Приоритет|Возможность и граница|Приёмка|Срез|Вопрос|
|---|---|---|---|---|---|---|---|
|[WF01](../audit/REQUIREMENTS_TRACEABILITY.md#wf01)|Согл.|[GAP-051](../audit/GAP_ANALYSIS.md#gap-051)|M/W|Зафиксировать решения П1–П3, версии и границу утверждения. Разнос остальной документации позже|—|—|[Q01](MVP_OPEN_QUESTIONS.md#q01)|
|[WF02](../audit/REQUIREMENTS_TRACEABILITY.md#wf02)|Согл.|[GAP-051](../audit/GAP_ANALYSIS.md#gap-051)|M|Контекст срезов, их зависимости и приёмку передать в проверяемый рабочий процесс|—|—|[Q14](MVP_OPEN_QUESTIONS.md#q14)|
|[WF03](../audit/REQUIREMENTS_TRACEABILITY.md#wf03)|Рек.|[GAP-001](../audit/GAP_ANALYSIS.md#gap-001)|M|Проверять порядок VS1–VS5 игровыми результатами|[AC01](MVP_SCOPE.md#ac01), [AC02](MVP_SCOPE.md#ac02)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q01](MVP_OPEN_QUESTIONS.md#q01)|
|[WF04](../audit/REQUIREMENTS_TRACEABILITY.md#wf04)|Вопр.|[GAP-051](../audit/GAP_ANALYSIS.md#gap-051)|M|Проверить инструменты и актуальность рекомендаций до реализации|—|—|[Q14](MVP_OPEN_QUESTIONS.md#q14)|
|[WF05](../audit/REQUIREMENTS_TRACEABILITY.md#wf05)|Рек.|[GAP-051](../audit/GAP_ANALYSIS.md#gap-051)|W|Список библиотек и CI не является обязательным набором|—|—|[Q14](MVP_OPEN_QUESTIONS.md#q14)|
|[WF06](../audit/REQUIREMENTS_TRACEABILITY.md#wf06)|Рек.|[GAP-004](../audit/GAP_ANALYSIS.md#gap-004)|W|Физическая раскладка каталогов не определяет границы|—|—|[Q10](MVP_OPEN_QUESTIONS.md#q10)|
|[WF07](../audit/REQUIREMENTS_TRACEABILITY.md#wf07)|Согл.|[GAP-051](../audit/GAP_ANALYSIS.md#gap-051), [GAP-052](../audit/GAP_ANALYSIS.md#gap-052)|M|Повторная сверка, описание контрактов, проверка среды и рекомендаций нужны до реализации|—|—|[Q14](MVP_OPEN_QUESTIONS.md#q14)|
|[WF08](../audit/REQUIREMENTS_TRACEABILITY.md#wf08)|Выв.|[GAP-052](../audit/GAP_ANALYSIS.md#gap-052)|M|[Сравнение с прототипом](#comparison) обязательно сверх проверок G1, G2, G8|[AC09](MVP_SCOPE.md#ac09), [AC12](MVP_SCOPE.md#ac12)|[VS1](MVP_VERTICAL_SLICES.md#vs1), [VS3](MVP_VERTICAL_SLICES.md#vs3), [VS5](MVP_VERTICAL_SLICES.md#vs5)|[Q05](MVP_OPEN_QUESTIONS.md#q05)|

<a id="workflow"></a>
### Свидетельства для организационных требований

|ID|Что проверить до перехода к реализации|
|---|---|
|WF01|Есть явное решение владельца по [Q01–Q05](MVP_OPEN_QUESTIONS.md#owner), версии источников различимы. [Запись Stage 4](MVP_DECISION_LOG.md#owner) не меняет концепцию|
|WF02|По выбранному [срезу](MVP_VERTICAL_SLICES.md) можно восстановить контекст, зависимости, ожидаемое поведение и проверки в рабочем процессе разработки|
|WF04|По [Q14](MVP_OPEN_QUESTIONS.md#q14) записан результат проверки доступности, роли и ограничений каждого рассматриваемого инструмента на выбранной задаче|
|WF07|Сверить код и инструменты, зафиксировать решения о контрактах, среде и допустимых расхождениях по [Q05](MVP_OPEN_QUESTIONS.md#q05) и [Q06–Q15](MVP_OPEN_QUESTIONS.md#design). Внешние проверки ещё предстоят|

<a id="comparison"></a>
### WF08 · Сравнение по Q05

[Аудит](../audit/CODEBASE_AUDIT.md) и [ограничения сравнения](../audit/AUDIT_REVIEW.md#migration) задают наблюдения. Правая колонка — требуемое поведение, его ещё предстоит проверить.

|Контроль|Путь прототипа|«Переправа» · G1, G2, G8|
|---|---|---|
|Отправка и оплата|Вложение в караван списывается сразу, состояние похода остаётся у события|После проверки бюджета один платёж подрядчику, списание материала, занятие труда. Казна изменяется только через финансовый учёт|
|Переход и результат|До первого решения два перехода. Поздняя выплата привязана к походу, исторический множитель не подтверждён|Начало в году 1. После оплаты на открытии следующего года видно назначение, до перевозок меняется мощность. Возврата капитала нет|
|Ошибка и повтор|Отрицательная трата на бал увеличивает казну. Согласованного повторного запуска из снимка нет|Недопустимый расход отвергается целиком. Сбой и повтор проверяются по N07, обязательство переживает загрузку|

До реализации сравнить постепенное выделение и изолированное ядро по единственному месту записи, полноте восстановления, запуску без терминала и числу временных связей. Затем проверить выбранный путь по VS1, VS3 и VS5. Изменение назначения платежа осознанно. Два ядра и совместимая поставка не требуются.

<a id="extras"></a>
## Дополнения и необязательные улучшения

Это необязательные возможности, вне счётчика исходных строк. Условия их отдельной проверки приведены в [MoSCoW](MVP_SCOPE.md#priority). Отложены S1 и C1–C3. S2 остаётся дополнительным показом. При отсутствии улучшения соответствующий AC продолжает проверять основной путь.

|Предложение|Основание и разрыв|Приоритет|Проверка при включении|Срез|
|---|---|---|---|---|
|S1 · Сопоставление отчётов|DA02, DA04 · GAP-014|S|Сравнить две независимые сводки, AC08|VS5|
|S2 · Предупреждение при редактировании|FR07, DR34 · GAP-003, GAP-037|S|Проверить риск и его снятие в G6, AC06|VS4|
|C1 · Повтор старта одной командой|SI06, NF01 · GAP-012, GAP-013|C|Сравнить с явным повтором входов, AC11|VS5|
|C2 · Схема поставок|DR06 · GAP-031|C|Сопоставить со сделками G3, AC04|VS3|
|C3 · Независимые потоки RNG|SI07 · GAP-012|C|Изменение числа иных бросков не меняет погодный ряд, AC11|VS5|

### Обратный указатель по игровым возможностям

|Возможность|Основные сценарии|По каким решениям проверять|
|---|---|---|
|F1 · Кампания|[G6](MVP_GAMEPLAY_SCENARIOS.md#g6), [G9](MVP_GAMEPLAY_SCENARIOS.md#g9)|Q01, Q02, N05|
|F2 · Календарь и интерфейс|[G1](MVP_GAMEPLAY_SCENARIOS.md#g1), [G8](MVP_GAMEPLAY_SCENARIOS.md#g8), [G9](MVP_GAMEPLAY_SCENARIOS.md#g9)|Q04, Q09, Q14, N04, N07|
|F3 · Население|[G5](MVP_GAMEPLAY_SCENARIOS.md#g5), [G6](MVP_GAMEPLAY_SCENARIOS.md#g6)|Q03, Q06, N05, N06|
|F4 · Производство|[G2](MVP_GAMEPLAY_SCENARIOS.md#g2), [G5](MVP_GAMEPLAY_SCENARIOS.md#g5)|Q03, Q07, N06|
|F5 · Рынки|[G3](MVP_GAMEPLAY_SCENARIOS.md#g3), [G7](MVP_GAMEPLAY_SCENARIOS.md#g7)|Q03, Q07, Q09, N01, N02|
|F6 · Казна|[G1](MVP_GAMEPLAY_SCENARIOS.md#g1), [G4](MVP_GAMEPLAY_SCENARIOS.md#g4)|Q03, Q07, Q08, N01, N02|
|F7 · Переправа|[G2](MVP_GAMEPLAY_SCENARIOS.md#g2), [G3](MVP_GAMEPLAY_SCENARIOS.md#g3)|Q03, Q05, Q09, N01|
|F8 · Власть|[G4](MVP_GAMEPLAY_SCENARIOS.md#g4), [G6](MVP_GAMEPLAY_SCENARIOS.md#g6)|Q02, Q08, N03|
|F9 · Самостоятельные решения|[G7](MVP_GAMEPLAY_SCENARIOS.md#g7)|Q04, Q13, N04|
|F10 · Продолжение|[G8](MVP_GAMEPLAY_SCENARIOS.md#g8), [G9](MVP_GAMEPLAY_SCENARIOS.md#g9)|Q10–Q12, Q15, N05, N07|

<a id="findings"></a>
## Решения и поправки Stage 4

[П1](MVP_DECISION_LOG.md#owner) охватывает F1, F2, F9, F10 и WF01/WF08. П2 задаёт F3–F7. П3 связывает F1, F6, F8 и F9. Для перехода от решения к первичным строкам использовать таблицу ниже и указатель F выше. Для остальных Q сохранены обратные связи в [реестре](MVP_OPEN_QUESTIONS.md). У всех поправок статус «принята в спецификацию». [Отчёт](MVP_FINALIZATION_REPORT.md#applied) указывает места применения. Группы связей относятся к поправке целиком. Они не добавляют пар в исходный реестр и не означают, что каждый срез проверяет каждый AC полностью.

|Ревью и основание|Требования|Затронутые GAP|Функции|Пробы|Срезы|Критерии|Решения и уточнения|
|---|---|---|---|---|---|---|---|
|[R01](review/MVP_REVIEW.md#r01) · П2|DR06, DR44, DR45, SI10, SI12|GAP-010, GAP-029–GAP-032|F3, F5, F6|[G3](MVP_GAMEPLAY_SCENARIOS.md#g3), [G5](MVP_GAMEPLAY_SCENARIOS.md#g5)|VS2–VS3|AC04, AC05, AC08|Q03, Q07, Q09, [N01](MVP_OPEN_QUESTIONS.md#n01)|
|[R02](review/MVP_REVIEW.md#r02) · П2|DR44, SI09, SI12|GAP-010, GAP-029, GAP-030|F4–F6|[G1](MVP_GAMEPLAY_SCENARIOS.md#g1), [G3](MVP_GAMEPLAY_SCENARIOS.md#g3), [G9](MVP_GAMEPLAY_SCENARIOS.md#g9)|VS2–VS3, VS5|AC04, AC08, AC16, AC18|Q03, Q09, [N02](MVP_OPEN_QUESTIONS.md#n02), Q15|
|[R03](review/MVP_REVIEW.md#r03) · П2|FR10, DR03, DR26, SI10|GAP-001, GAP-021, GAP-029, GAP-032, GAP-054|F3, F6, F7|[G1](MVP_GAMEPLAY_SCENARIOS.md#g1), [G2](MVP_GAMEPLAY_SCENARIOS.md#g2), [G9](MVP_GAMEPLAY_SCENARIOS.md#g9)|VS3, VS5|AC02, AC05, AC18|Q03, Q15, [N04](MVP_OPEN_QUESTIONS.md#n04)|
|[R04](review/MVP_REVIEW.md#r04) · П3|FR03, DR28, DR29, DR31, DR34, SI05|GAP-002, GAP-011, GAP-033, GAP-035–GAP-037|F8, F9|[G4](MVP_GAMEPLAY_SCENARIOS.md#g4), [G6](MVP_GAMEPLAY_SCENARIOS.md#g6), [G8](MVP_GAMEPLAY_SCENARIOS.md#g8)|VS4–VS5|AC05, AC06, AC10, AC11|Q02, Q08, [N03](MVP_OPEN_QUESTIONS.md#n03)|
|[R05](review/MVP_REVIEW.md#r05) · П1, П2|FR10, DA05, DA10, AI02, SI06, NF01, TE03|GAP-001, GAP-012, GAP-013, GAP-016, GAP-041, GAP-049|F2, F9, F10|[G7](MVP_GAMEPLAY_SCENARIOS.md#g7), [G9](MVP_GAMEPLAY_SCENARIOS.md#g9)|VS2, VS4, VS5|AC02, AC07, AC11, AC18|Q04, Q11, Q13, Q15, [N04](MVP_OPEN_QUESTIONS.md#n04)|
|[R06](review/MVP_REVIEW.md#r06) · П1, П3|FR03, FR05, DR18, DA02, SI11|GAP-001, GAP-002, GAP-014, GAP-022|F1, F3, F10|[G5](MVP_GAMEPLAY_SCENARIOS.md#g5), [G6](MVP_GAMEPLAY_SCENARIOS.md#g6), [G9](MVP_GAMEPLAY_SCENARIOS.md#g9)|VS2, VS4–VS5|AC01, AC08, AC12|Q01, Q02, Q06, [N05](MVP_OPEN_QUESTIONS.md#n05)|
|[R07](review/MVP_REVIEW.md#r07) · П2|DR08, DR11, DR45, SI09–SI11|GAP-022, GAP-025, GAP-026, GAP-028, GAP-029, GAP-032|F3–F6|[G5](MVP_GAMEPLAY_SCENARIOS.md#g5), [G9](MVP_GAMEPLAY_SCENARIOS.md#g9)|VS2–VS3, VS5|AC03, AC08, AC16, AC18|Q06, Q07, Q15, [N06](MVP_OPEN_QUESTIONS.md#n06)|
|[R08](review/MVP_REVIEW.md#r08) · П1|AR08, AR11, AR12, DA08, DA10, SI14|GAP-007, GAP-008, GAP-014–GAP-017|F2, F10|[G8](MVP_GAMEPLAY_SCENARIOS.md#g8), [G9](MVP_GAMEPLAY_SCENARIOS.md#g9)|VS1, VS3, VS5|AC09, AC11, AC12|Q10–Q12, [N07](MVP_OPEN_QUESTIONS.md#n07)|
|[R09](review/MVP_REVIEW.md#r09) · П1–П3|NF05, TE01, TE04–TE06|GAP-046, GAP-049–GAP-051|F1, F10|[G9](MVP_GAMEPLAY_SCENARIOS.md#g9)|VS5|AC15–AC18|Q14, Q15|
|[R10](review/MVP_REVIEW.md#r10) · П1, П3|AR05, NF06, WF08, DR31|GAP-036, GAP-047, GAP-052|F3, F8, F10|[G1](MVP_GAMEPLAY_SCENARIOS.md#g1), [G4](MVP_GAMEPLAY_SCENARIOS.md#g4), [G6](MVP_GAMEPLAY_SCENARIOS.md#g6), [G7](MVP_GAMEPLAY_SCENARIOS.md#g7), [G8](MVP_GAMEPLAY_SCENARIOS.md#g8)|VS1–VS5|AC05, AC06, AC09, AC12, AC14, AC17|Q05, Q08, Q10, Q16|
