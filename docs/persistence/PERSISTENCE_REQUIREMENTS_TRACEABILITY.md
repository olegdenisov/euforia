---
stage: 10
status: Proposed
---

# Трассировка Stage 10

Нормативные тексты остаются в [аудите](../audit/REQUIREMENTS_TRACEABILITY.md), [MVP](../planning/MVP_REQUIREMENTS_TRACEABILITY.md) и [Domain 1.0](../domain/DOMAIN_REQUIREMENTS_TRACEABILITY.md). Продолжение [матрицы Stage 8](../architecture/ARCHITECTURE_REQUIREMENTS_TRACEABILITY.md) и [матрицы Stage 9](../simulation/SIMULATION_REQUIREMENTS_TRACEABILITY.md). Строка ниже адресует механизм и проверку хранения **в пределах** утверждённого требования. Ни одна запись не закрывает GAP.

**Метод сверки.** Взять ID строк аудита и пары с GAP только из колонки разрывов, обратить ссылки на требования в заголовочной части [карточек GAP](../audit/GAP_ANALYSIS.md) и сравнить множества в обе стороны. Для матриц MVP, Domain, Architecture, Simulation и Stage 10 сопоставить ID, пары и назначение категории каждому ID. Из [AC](../planning/MVP_SCOPE.md#acceptance) развернуть диапазоны G включительно, в частности G7–G9 у AC13. Сопоставить с обратным перечнем «Проверки» в [сценариях](../planning/MVP_GAMEPLAY_SCENARIOS.md), матрицами Domain и следующих этапов. Ссылки на дополнительные пробы не добавляют нормативных пар.

Итог сверки — 135 ID и 165 пар с 54 GAP. Категории 52 M, 33 M/W, 49 W и 1 C. Сохранены 18 AC и 62 связи AC–G. Разностей по указанным множествам нет.

## Как читать таблицу

Для каждой обязательной части соединить строку требования с одноимённой строкой механизма. В ней заданы [контракты](PERSISTENCE_CONTRACTS.md), гарантия и ADR. Данные — номера [реестра](PERSISTENCE_DATA_MODEL.md#inventory). AC и VS — исходные ссылки на приёмку и срез реализации или интеграции. Ранняя частичная реализация по [срезам](PERSISTENCE_ARCHITECTURE.md#slices) не меняет эти привязки. Все обязательные механизмы покрыты **проектным решением**, требуют **реализации** и отдельно **проверки**. Конкретный способ проверки дан в строке и [передаче Stage 11](TESTING_STRATEGY_HANDOFF.md).

|Механизм|Контракт|Гарантия на границе|ADR|
|---|---|---|---|
|Старт|P1 P7 P9|Проверенная неизменная редакция исходных условий и A1|002, 010, 014|
|Год|P2 P4 P5|Один переход конкретного A, чтение не движет время|003, 006, 012|
|Итог|P4 P9|Терминал и основания без следующего открытия|006, 011|
|Власть|P4 P9|Исторические полномочия, решения и серии не перезаписываются|002, 009, 011|
|Срок|P4 P9 P10|Адрес, основание, порядок и один исход на пути|006, 007, 011, 014|
|Слот|P1 P4 P9 P10|Точная позиция и происхождение случайного воздействия|008, 014|
|Поток|P4 P9 P10|Проверяемая одновременность сторон и балансов|002, 003, 011, 012|
|Налог|P4 P9|Полная цепь нормы и накоплений по продавцу|002, 006, 011|
|Память|P4 P9 P10|Точные остатки, роли и основания сброса|002, 011, 014|
|Идентичность|P3 P8 P9|Постоянство типизированных ссылок и изоляция пути|002, 013|
|Порт|P1–P10 в пределах среза|Только прикладные действия, владельцы и автономный доступ|001, 004, 005, 010|
|Видимость|P3 P4 P9|Чтение только доставленного по праву на дату|004, 009, 011|
|История|P3 P4|Неподменяемые свидетельства и прежние сведения|009, 011|
|Запись|P1 P4–P6 P8|Полный пакет, отказ или запрет до выяснения|003, 010, 012|
|Загрузка|P2 P3 P7 P9|Проверенный комплект до смены сессии|010, 011, 014|
|Формат|P7 P9 P10|Точность, доступные определения, проверенная миграция|010, 014|
|Повтор|P3 P10|Равенство одной истории и диагностика первой разницы|007, 008, 011, 014|
|Ветка|P3 P8 P10|Точный предок, самостоятельное право и сопоставимость|002, 008, 013|
|Замер|P4 P6 P9 P10|Наблюдаемы размер, результат и затраты, без обещания скорости|010, 011, 012|

**Вне** означает отсутствие собственного контракта Persistence у организационных требований. **Отложено** означает W или опциональное C без включения в MVP. У M/W применяется только обязательная часть. Для DA12 выбор носителя служит DA08, для SI07 остаётся отложенной C3. **Исследование** дополнительно относится к DR44/N02, DR11/N06, FR10, NF05, TE04, Q15, DM-R14–DM-R16, H1–H3. Обязательность сбора данных сохраняется, исход открыт. Автоматические проверки не закрывают WF08.

<a id="ac"></a>
## Критерии и сценарии

|AC|G|Свидетельство Persistence|
|---|---|---|
|AC01|G6 G9|Год и Итог, A1, три исхода и края окна|
|AC02|G1 G2 G3 G9|Ветка, законные расходы и знак двух сравнений|
|AC03|G5|Память, погода, труд и фактический посев|
|AC04|G1 G2 G3 G4 G5|Поток, общий путь, спор и U/S|
|AC05|G1 G2 G3 G4|Налог, общий бюджет, выручка и недобор|
|AC06|G4 G6|Власть, истечение, серия и мандат|
|AC07|G4 G7|Видимость, права до отказа|
|AC08|G1 G2 G3 G4 G5 G6 G7 G8|Поток, сверка всех сторон и прошлого|
|AC09|G8|Запись, ключ и судьба при обрыве|
|AC10|G2 G4 G6 G8|Срок, единственность и действительная отмена|
|AC11|G3 G4 G6 G7 G8 G9|Повтор, полный состав N07 по границам|
|AC12|G2 G4 G6 G8|Загрузка, совместимость и ссылки|
|AC13|G1 G7 G8 G9|Порт, единый автономный путь|
|AC14|G3 G7 G8|Порт, владельцы, пакет и вариант данных|
|AC15|G1 G2 G3 G4 G5 G6 G7 G8 G9|Повтор, полный запуск и F.01|
|AC16|G9|Замер, причины остановок и 200 отчётов|
|AC17|G9|Замер, H1 и решение по превышениям|
|AC18|G9|Ветка, ответы людей и H2/H3 отдельно|

<a id="requirements"></a>
## Требования и разрывы

|ID|Категория|GAP|Механизм|Данные|Проверка|AC|VS|
|---|---|---|---|---|---|---|---|
|[FR01](../audit/REQUIREMENTS_TRACEABILITY.md#fr01)|M/W|GAP-001, GAP-002|Старт|01–04|G9 базы провинций не изменились после загрузки|AC01, AC02|VS5|
|[FR02](../audit/REQUIREMENTS_TRACEABILITY.md#fr02)|M|GAP-002, GAP-035|Власть|29–32|G6 запрет после отзыва, совет не тратит|AC06|VS4|
|[FR03](../audit/REQUIREMENTS_TRACEABILITY.md#fr03)|M/W|GAP-002|Власть|01,29,31|G6 прежняя казна и заказ после смены лица|AC01, AC06|VS4, VS5|
|[FR04](../audit/REQUIREMENTS_TRACEABILITY.md#fr04)|W|GAP-002|Отложено|—|—|—|—|
|[FR05](../audit/REQUIREMENTS_TRACEABILITY.md#fr05)|M/W|GAP-001, GAP-002|Итог|03,04,16|G9 границы голода 17/18 и резерв ±1|AC01, AC18|VS5|
|[FR06](../audit/REQUIREMENTS_TRACEABILITY.md#fr06)|M/W|GAP-003, GAP-009|Год|06,10,35|G8 пауза, ввод и чтение не закрывают A|AC01, AC10|VS1, VS5|
|[FR07](../audit/REQUIREMENTS_TRACEABILITY.md#fr07)|M/W|GAP-003, GAP-011|Срок|07,29,30,32|G6 пропуск отличим от отказа после загрузки|AC06, AC10|VS4|
|[FR08](../audit/REQUIREMENTS_TRACEABILITY.md#fr08)|W|GAP-019|Отложено|—|—|—|—|
|[FR09](../audit/REQUIREMENTS_TRACEABILITY.md#fr09)|M/W|GAP-018|Старт|02,03,11|G9 отказ при неполном старте|AC01, AC14|VS5|
|[FR10](../audit/REQUIREMENTS_TRACEABILITY.md#fr10)|M|GAP-001|Ветка|03,04,16,34|G9 три исхода, кризис и две строгие пары|AC01, AC02, AC18|VS5|
|[DR01](../audit/REQUIREMENTS_TRACEABILITY.md#dr01)|M/W|GAP-019|Старт|11,13|G3 два конца и одна общая мощность|AC04|VS3|
|[DR02](../audit/REQUIREMENTS_TRACEABILITY.md#dr02)|M/W|GAP-020|Слот|08,09,12|G5 погода после посева по каждому месту|AC03|VS2|
|[DR03](../audit/REQUIREMENTS_TRACEABILITY.md#dr03)|M/W|GAP-021|Срок|07,13,17,20,21,26|G2 заказ 12 и один +4 до сезона|AC04, AC10|VS3|
|[DR04](../audit/REQUIREMENTS_TRACEABILITY.md#dr04)|W|GAP-021|Отложено|—|—|—|—|
|[DR05](../audit/REQUIREMENTS_TRACEABILITY.md#dr05)|W|GAP-020|Отложено|—|—|—|—|
|[DR06](../audit/REQUIREMENTS_TRACEABILITY.md#dr06)|M|GAP-025, GAP-031|Поток|13,21,23,27|G3 защита до исхода еды и общий предел|AC04, AC08|VS3|
|[DR07](../audit/REQUIREMENTS_TRACEABILITY.md#dr07)|M/W|GAP-028, GAP-048|Поток|17–19,21|G5 нулевой вход и фактический выпуск|AC03, AC08|VS2|
|[DR08](../audit/REQUIREMENTS_TRACEABILITY.md#dr08)|M/W|GAP-026|Идентичность|05,18,21,26|G5 пустая группа сохраняет имущество|AC08, AC14|VS1, VS2|
|[DR09](../audit/REQUIREMENTS_TRACEABILITY.md#dr09)|W|GAP-026, GAP-032|Отложено|—|—|—|—|
|[DR10](../audit/REQUIREMENTS_TRACEABILITY.md#dr10)|M/W|GAP-027|Поток|17,19,20|G2 два дня работ уменьшают заготовку|AC03, AC08|VS2, VS3|
|[DR11](../audit/REQUIREMENTS_TRACEABILITY.md#dr11)|M/W|GAP-028|Память|11,19,21,22|G5 две меры после потери дают одну, N06|AC03|VS2|
|[DR12](../audit/REQUIREMENTS_TRACEABILITY.md#dr12)|W|GAP-028|Отложено|—|—|—|—|
|[DR13](../audit/REQUIREMENTS_TRACEABILITY.md#dr13)|M/W|GAP-033|Налог|23,28,30,31|G4 дробление продаж и недобор без долга|AC05, AC06|VS4|
|[DR14](../audit/REQUIREMENTS_TRACEABILITY.md#dr14)|M/W|GAP-033|Поток|03,26–28|G1 расход и поступление парны до и после удержания|AC05, AC08|VS1, VS4|
|[DR15](../audit/REQUIREMENTS_TRACEABILITY.md#dr15)|W|GAP-034|Отложено|—|—|—|—|
|[DR16](../audit/REQUIREMENTS_TRACEABILITY.md#dr16)|W|GAP-034|Отложено|—|—|—|—|
|[DR17](../audit/REQUIREMENTS_TRACEABILITY.md#dr17)|W|GAP-031|Отложено|—|—|—|—|
|[DR18](../audit/REQUIREMENTS_TRACEABILITY.md#dr18)|M/W|GAP-022|Память|14,15|G5 численность 4 при разных долях|AC03, AC08|VS2|
|[DR19](../audit/REQUIREMENTS_TRACEABILITY.md#dr19)|M/W|GAP-023|Поток|16–18,26–28|G5 доход не равен доступному остатку|AC05, AC06|VS2, VS4|
|[DR20](../audit/REQUIREMENTS_TRACEABILITY.md#dr20)|W|GAP-024|Отложено|—|—|—|—|
|[DR21](../audit/REQUIREMENTS_TRACEABILITY.md#dr21)|W|GAP-022|Отложено|—|—|—|—|
|[DR22](../audit/REQUIREMENTS_TRACEABILITY.md#dr22)|W|GAP-024, GAP-048|Отложено|—|—|—|—|
|[DR23](../audit/REQUIREMENTS_TRACEABILITY.md#dr23)|W|GAP-054|Отложено|—|—|—|—|
|[DR24](../audit/REQUIREMENTS_TRACEABILITY.md#dr24)|W|GAP-023|Отложено|—|—|—|—|
|[DR25](../audit/REQUIREMENTS_TRACEABILITY.md#dr25)|W|GAP-023|Отложено|—|—|—|—|
|[DR26](../audit/REQUIREMENTS_TRACEABILITY.md#dr26)|M/W|GAP-054|Поток|16,21,23,26,27|G1 0/5/6/12, казна платит за другого|AC02, AC05, AC08|VS1, VS3, VS4, VS5|
|[DR27](../audit/REQUIREMENTS_TRACEABILITY.md#dr27)|W|GAP-054|Отложено|—|—|—|—|
|[DR28](../audit/REQUIREMENTS_TRACEABILITY.md#dr28)|M/W|GAP-035|Власть|29,30|G4 вето и законное исполнение различны|AC06|VS4|
|[DR29](../audit/REQUIREMENTS_TRACEABILITY.md#dr29)|M/W|GAP-037|Власть|28–32|G6 смена признания не меняет прошлую уплату|AC01, AC06|VS4, VS5|
|[DR30](../audit/REQUIREMENTS_TRACEABILITY.md#dr30)|W|GAP-035, GAP-037|Отложено|—|—|—|—|
|[DR31](../audit/REQUIREMENTS_TRACEABILITY.md#dr31)|M/W|GAP-036|Срок|07,29,30|G4 истечение в G.02, новое разрешение|AC05, AC06|VS4|
|[DR32](../audit/REQUIREMENTS_TRACEABILITY.md#dr32)|W|GAP-035|Отложено|—|—|—|—|
|[DR33](../audit/REQUIREMENTS_TRACEABILITY.md#dr33)|W|GAP-037|Отложено|—|—|—|—|
|[DR34](../audit/REQUIREMENTS_TRACEABILITY.md#dr34)|M/W|GAP-037|Власть|16,28,31,32|G6 повторный голод и смена причины|AC06|VS4|
|[DR35](../audit/REQUIREMENTS_TRACEABILITY.md#dr35)|W|GAP-037|Отложено|—|—|—|—|
|[DR36](../audit/REQUIREMENTS_TRACEABILITY.md#dr36)|W|GAP-038|Отложено|—|—|—|—|
|[DR37](../audit/REQUIREMENTS_TRACEABILITY.md#dr37)|W|GAP-038|Отложено|—|—|—|—|
|[DR38](../audit/REQUIREMENTS_TRACEABILITY.md#dr38)|W|GAP-038|Отложено|—|—|—|—|
|[DR39](../audit/REQUIREMENTS_TRACEABILITY.md#dr39)|W|GAP-039|Отложено|—|—|—|—|
|[DR40](../audit/REQUIREMENTS_TRACEABILITY.md#dr40)|W|GAP-040|Отложено|—|—|—|—|
|[DR41](../audit/REQUIREMENTS_TRACEABILITY.md#dr41)|W|GAP-040|Отложено|—|—|—|—|
|[DR42](../audit/REQUIREMENTS_TRACEABILITY.md#dr42)|W|GAP-041|Отложено|—|—|—|—|
|[DR43](../audit/REQUIREMENTS_TRACEABILITY.md#dr43)|W|GAP-041|Отложено|—|—|—|—|
|[DR44](../audit/REQUIREMENTS_TRACEABILITY.md#dr44)|M|GAP-030|Поток|16,21,25|G3 знак U/S до порчи, пять режимов N02|AC04|VS2, VS3|
|[DR45](../audit/REQUIREMENTS_TRACEABILITY.md#dr45)|M|GAP-029|Поток|16,21,23|G1 выдача и одно фактическое списание|AC03, AC08|VS1, VS2|
|[AR01](../audit/REQUIREMENTS_TRACEABILITY.md#ar01)|M|GAP-004|Порт|01,35|Импорт ядра без SQLite, терминала и сети|AC14|VS1, VS5|
|[AR02](../audit/REQUIREMENTS_TRACEABILITY.md#ar02)|M|GAP-004|Порт|01–35|Граф импортов и вызовы записи только из Application|AC14|VS1, VS5|
|[AR03](../audit/REQUIREMENTS_TRACEABILITY.md#ar03)|M/W|GAP-004, GAP-053|Порт|06,10,34|Одинаковые результаты CLI и headless после P9|AC13, AC14|VS1, VS5|
|[AR04](../audit/REQUIREMENTS_TRACEABILITY.md#ar04)|M|GAP-018|Старт|02,11,13|G3 изменить вместимость данными, повторить старое|AC14|VS3, VS5|
|[AR05](../audit/REQUIREMENTS_TRACEABILITY.md#ar05)|M|GAP-047|Порт|14,17,18,19|G7 пакет четырёх норм и отдельный выбор Х|AC14, AC17|VS2, VS5|
|[AR06](../audit/REQUIREMENTS_TRACEABILITY.md#ar06)|W|GAP-047|Отложено|—|—|—|—|
|[AR07](../audit/REQUIREMENTS_TRACEABILITY.md#ar07)|M|GAP-005|Порт|05,21,26|G7 копия запроса не меняет секцию|AC08, AC14|VS1, VS5|
|[AR08](../audit/REQUIREMENTS_TRACEABILITY.md#ar08)|M|GAP-007|Видимость|10,29,34|G7 отказ до закрытых условий, намерение без commit|AC07, AC14|VS1, VS4|
|[AR09](../audit/REQUIREMENTS_TRACEABILITY.md#ar09)|M|GAP-007|История|10,33,34|G1 различить ввод, факт и сообщение|AC09|VS1, VS5|
|[AR10](../audit/REQUIREMENTS_TRACEABILITY.md#ar10)|M|GAP-007, GAP-011|Срок|07,13,32|G2 G6 адресат, условие, порядок и мотив|AC10|VS3, VS4|
|[AR11](../audit/REQUIREMENTS_TRACEABILITY.md#ar11)|M|GAP-008|Запись|01–35|PCE-01–03 подготовка и публикация раздельны|AC08, AC09|VS1, VS5|
|[AR12](../audit/REQUIREMENTS_TRACEABILITY.md#ar12)|M|GAP-008, GAP-014|Запись|33–35|PCE-01 нет состояния без фактов|AC09, AC12|VS1, VS5|
|[AR13](../audit/REQUIREMENTS_TRACEABILITY.md#ar13)|W|GAP-007|Отложено|—|—|—|—|
|[AR14](../audit/REQUIREMENTS_TRACEABILITY.md#ar14)|W|GAP-004|Отложено|—|—|—|—|
|[NF01](../audit/REQUIREMENTS_TRACEABILITY.md#nf01)|M|GAP-013|Повтор|01–35|Два процесса и даты, первая разница до позиции|AC11|VS5|
|[NF02](../audit/REQUIREMENTS_TRACEABILITY.md#nf02)|M|GAP-013, GAP-047|Повтор|01–35|Сверить каждую оптимизацию по полному AC11|AC11, AC17|VS5|
|[NF03](../audit/REQUIREMENTS_TRACEABILITY.md#nf03)|W|GAP-048|Отложено|—|—|—|—|
|[NF04](../audit/REQUIREMENTS_TRACEABILITY.md#nf04)|M|GAP-047|Замер|33–35|Стоимость на заявленной сборке до ускорения|AC17|VS5|
|[NF05](../audit/REQUIREMENTS_TRACEABILITY.md#nf05)|M|GAP-046|Замер|01–35|H1 медианы, p95, память и размеры|AC08, AC16, AC17|VS5|
|[NF06](../audit/REQUIREMENTS_TRACEABILITY.md#nf06)|M/W|GAP-047|Порт|14–17,19|G7 перестановка четырёх строк не меняет итог|AC11, AC14, AC17|VS2, VS5|
|[NF07](../audit/REQUIREMENTS_TRACEABILITY.md#nf07)|M|GAP-013|Повтор|02,06,08–10|Сопоставить среды, редакции и позиции|AC11|VS5|
|[DA01](../audit/REQUIREMENTS_TRACEABILITY.md#da01)|M|GAP-005|Порт|05,11–34|G7 отказ изменения через возвращённые данные|AC08, AC14|VS1, VS5|
|[DA02](../audit/REQUIREMENTS_TRACEABILITY.md#da02)|M|GAP-014|История|14,16,21,25|G9 голод выбывшей группы не исчезает|AC08, AC12|VS1, VS5|
|[DA03](../audit/REQUIREMENTS_TRACEABILITY.md#da03)|M|GAP-006|Идентичность|01,05,33,34|PCE-07 и 17 тип и путь идентичности|AC08, AC12|VS1, VS5|
|[DA04](../audit/REQUIREMENTS_TRACEABILITY.md#da04)|M|GAP-014|История|13,29,31–34|G8 прежняя сводка доступна после t+2|AC09, AC12|VS1, VS5|
|[DA05](../audit/REQUIREMENTS_TRACEABILITY.md#da05)|M|GAP-041|Видимость|34|G7 оценка 1 до помощи и голод 0 после|AC07, AC11|VS2, VS4|
|[DA06](../audit/REQUIREMENTS_TRACEABILITY.md#da06)|W|GAP-048|Отложено|—|—|—|—|
|[DA07](../audit/REQUIREMENTS_TRACEABILITY.md#da07)|M/W|GAP-018|Старт|02,03,06|G9 полный A1 без скрытого перехода|AC01, AC14|VS5|
|[DA08](../audit/REQUIREMENTS_TRACEABILITY.md#da08)|M|GAP-015, GAP-017|Загрузка|01–35|G8 восстановить два срока для одного B.02 и срок C.01|AC12|VS3, VS5|
|[DA09](../audit/REQUIREMENTS_TRACEABILITY.md#da09)|M/W|GAP-017|Формат|01–35|PCE-19 и 25, перенос при второй поддерживаемой схеме|AC12|VS5|
|[DA10](../audit/REQUIREMENTS_TRACEABILITY.md#da10)|M|GAP-016|Повтор|08–10,29,35|G8 полный порядок и отличие отказа от пропуска|AC11, AC12|VS1, VS5|
|[DA11](../audit/REQUIREMENTS_TRACEABILITY.md#da11)|W|GAP-018|Отложено|—|—|—|—|
|[DA12](../audit/REQUIREMENTS_TRACEABILITY.md#da12)|W|GAP-015|Отложено|—|—|—|—|
|[DA13](../audit/REQUIREMENTS_TRACEABILITY.md#da13)|M|GAP-018|Формат|02,03,11|G3 иная вместимость не меняет прошлое|AC12, AC14|VS3, VS5|
|[DA14](../audit/REQUIREMENTS_TRACEABILITY.md#da14)|M/W|GAP-006|Идентичность|05,07,18,32|G6 известная неактивная цель против пропавшей|AC08, AC10, AC12|VS4, VS5|
|[SI01](../audit/REQUIREMENTS_TRACEABILITY.md#si01)|M|GAP-009|Год|06,10,35|G8 один год на ключ, повтор ничего не закрывает|AC01, AC10|VS1, VS5|
|[SI02](../audit/REQUIREMENTS_TRACEABILITY.md#si02)|M/W|GAP-010|Срок|06,07|G2 приёмка по сроку следующего года|AC10|VS3, VS5|
|[SI03](../audit/REQUIREMENTS_TRACEABILITY.md#si03)|M/W|GAP-010|Срок|06,07,33|PCE-27 лаг, цикл, фактическое чтение|AC10, AC11|VS3, VS5|
|[SI04](../audit/REQUIREMENTS_TRACEABILITY.md#si04)|W|GAP-010|Отложено|—|—|—|—|
|[SI05](../audit/REQUIREMENTS_TRACEABILITY.md#si05)|M|GAP-011|Срок|07,29–32|G6 ответ до истечения, обращение после реакции|AC06, AC10|VS3, VS4|
|[SI06](../audit/REQUIREMENTS_TRACEABILITY.md#si06)|M|GAP-012|Слот|08,09,12|PCE-11 и 12, векторы и отклонённое слово|AC09, AC11, AC12|VS2, VS5|
|[SI07](../audit/REQUIREMENTS_TRACEABILITY.md#si07)|C|GAP-012|Отложено|—|C3 при доказанной пользе|AC11|VS5|
|[SI08](../audit/REQUIREMENTS_TRACEABILITY.md#si08)|M/W|GAP-010, GAP-013, GAP-047|Повтор|06,23,24,33|G3 равенство при перестановке независимых входов|AC11|VS5|
|[SI09](../audit/REQUIREMENTS_TRACEABILITY.md#si09)|M|GAP-025, GAP-029|Поток|19,21,22|G5 сев, порча и промежуточный ноль|AC03, AC08|VS1, VS2, VS3|
|[SI10](../audit/REQUIREMENTS_TRACEABILITY.md#si10)|M|GAP-032|Поток|03,26–28|G3 встречная покупка при нуле невозможна|AC05, AC08|VS1, VS3, VS4|
|[SI11](../audit/REQUIREMENTS_TRACEABILITY.md#si11)|M|GAP-022|Память|14–17|G5 движение по группам, местам и стране|AC03, AC08|VS2|
|[SI12](../audit/REQUIREMENTS_TRACEABILITY.md#si12)|M|GAP-009, GAP-010|Год|06,07,35|G8 загрузка готового A без A.02|AC01, AC10|VS1, VS5|
|[SI13](../audit/REQUIREMENTS_TRACEABILITY.md#si13)|W|GAP-031|Отложено|—|—|—|—|
|[SI14](../audit/REQUIREMENTS_TRACEABILITY.md#si14)|M|GAP-008|Запись|01–35|G8 все точки матрицы отказов|AC09|VS1, VS5|
|[SI15](../audit/REQUIREMENTS_TRACEABILITY.md#si15)|M|GAP-025, GAP-032, GAP-046|Формат|15,22,28|G4 и G5 сверка округлений, PCE-31|AC08, AC17|VS1, VS5|
|[AI01](../audit/REQUIREMENTS_TRACEABILITY.md#ai01)|M/W|GAP-042|Видимость|19,20,29,34|G7 локальный выбор по своей доставке|AC07|VS2, VS4|
|[AI02](../audit/REQUIREMENTS_TRACEABILITY.md#ai02)|M|GAP-042, GAP-041|Видимость|19,23,34|G7 скрытая касса не влияет до раскрытия|AC07, AC14|VS2, VS4|
|[AI03](../audit/REQUIREMENTS_TRACEABILITY.md#ai03)|M|GAP-042|Порт|01–35|G9 от старта до replay без сети и моделей|AC13|VS5|
|[AI04](../audit/REQUIREMENTS_TRACEABILITY.md#ai04)|W|GAP-042|Отложено|—|—|—|—|
|[AI05](../audit/REQUIREMENTS_TRACEABILITY.md#ai05)|M/W|GAP-043, GAP-007|История|16,31–34|G6 протест следует из оснований|AC03, AC06|VS2, VS4|
|[AI06](../audit/REQUIREMENTS_TRACEABILITY.md#ai06)|W|GAP-043|Отложено|—|—|—|—|
|[AI07](../audit/REQUIREMENTS_TRACEABILITY.md#ai07)|W|GAP-016, GAP-043|Отложено|—|—|—|—|
|[AI08](../audit/REQUIREMENTS_TRACEABILITY.md#ai08)|W|GAP-043|Отложено|—|—|—|—|
|[AI09](../audit/REQUIREMENTS_TRACEABILITY.md#ai09)|W|GAP-043, GAP-044|Отложено|—|—|—|—|
|[AI10](../audit/REQUIREMENTS_TRACEABILITY.md#ai10)|M|GAP-051|Порт|02,35|Чистое окружение без инструментов разработки|AC13|VS5|
|[AI11](../audit/REQUIREMENTS_TRACEABILITY.md#ai11)|M|GAP-042|Видимость|19,23,30,34|G7 решение артели и совета по известному|AC07|VS2, VS4|
|[KE01](../audit/REQUIREMENTS_TRACEABILITY.md#ke01)|W|GAP-044|Отложено|—|—|—|—|
|[KE02](../audit/REQUIREMENTS_TRACEABILITY.md#ke02)|W|GAP-044, GAP-041|Отложено|—|—|—|—|
|[KE03](../audit/REQUIREMENTS_TRACEABILITY.md#ke03)|W|GAP-045|Отложено|—|—|—|—|
|[KE04](../audit/REQUIREMENTS_TRACEABILITY.md#ke04)|W|GAP-045|Отложено|—|—|—|—|
|[KE05](../audit/REQUIREMENTS_TRACEABILITY.md#ke05)|W|GAP-044, GAP-045|Отложено|—|—|—|—|
|[TE01](../audit/REQUIREMENTS_TRACEABILITY.md#te01)|M|GAP-049|Повтор|01–35|AC15 единый запуск с контролем пропусков|AC15, AC16|VS1, VS5|
|[TE02](../audit/REQUIREMENTS_TRACEABILITY.md#te02)|M|GAP-049|Загрузка|01–35|Отказы G8, ссылки, каждая заявленная миграция|AC08, AC09, AC12|VS1, VS5|
|[TE03](../audit/REQUIREMENTS_TRACEABILITY.md#te03)|M|GAP-049|Повтор|04,10,33,34|G9 сравнить исходы без сети|AC11, AC13, AC15|VS5|
|[TE04](../audit/REQUIREMENTS_TRACEABILITY.md#te04)|M|GAP-046, GAP-050|Замер|01–35|Протоколы H1 и рост 20/200|AC16, AC17|VS5|
|[TE05](../audit/REQUIREMENTS_TRACEABILITY.md#te05)|M|GAP-050|Повтор|33,34|G8 разница 6 → 5 в F.01 вне клиента|AC11, AC15, AC17|VS1, VS5|
|[TE06](../audit/REQUIREMENTS_TRACEABILITY.md#te06)|M|GAP-049, GAP-053|Порт|06,10,34|Конечный проход G1 и G9 без терминала|AC13, AC15|VS1, VS5|
|[WF01](../audit/REQUIREMENTS_TRACEABILITY.md#wf01)|M/W|GAP-051|Вне|—|Организация работ|—|—|
|[WF02](../audit/REQUIREMENTS_TRACEABILITY.md#wf02)|M|GAP-051|Вне|—|Организация работ|—|—|
|[WF03](../audit/REQUIREMENTS_TRACEABILITY.md#wf03)|M|GAP-001|Порт|02,33|Профили VS и повтор ранних случаев после интеграции|AC01, AC02|VS1, VS5|
|[WF04](../audit/REQUIREMENTS_TRACEABILITY.md#wf04)|M|GAP-051|Вне|—|Организация работ|—|—|
|[WF05](../audit/REQUIREMENTS_TRACEABILITY.md#wf05)|W|GAP-051|Отложено|—|—|—|—|
|[WF06](../audit/REQUIREMENTS_TRACEABILITY.md#wf06)|W|GAP-004|Отложено|—|—|—|—|
|[WF07](../audit/REQUIREMENTS_TRACEABILITY.md#wf07)|M|GAP-051, GAP-052|Вне|—|Организация работ|—|—|
|[WF08](../audit/REQUIREMENTS_TRACEABILITY.md#wf08)|M|GAP-052|Запись|07,13,26,35|Сравнить G1 G2 G8 с прототипом отдельно, открыто|AC09, AC12|VS1, VS3, VS5|

## Предметные поправки и роли

|Основание|Применение в проекте и проверка|Где проявляется|
|---|---|---|
|П1, F1 F2 F10, OD-03|D01 D15 D16, старт, год, исход, ветвь, повтор|G6 G8 G9, VS1 VS4 VS5|
|П2, F3 F4 F5 F6 F7, OD-01 OD-02|D02 D03 D04 D05 D06 D07 D08 D09 D10 D11, память, потоки, сроки и налог|G1 G2 G3 G4 G5 G7, VS1–VS5|
|П3, F8 F9, OD-03|D12 D13 D14, власть и видимость|G4 G6 G7 G8, VS4 VS5|
|OD-04|Открытые исследования и проверяемые основания вместо утверждения баланса|G3 G4 G5 G6 G9, VS2–VS5|
|R01, DM-R05|N01, две границы защиты, покупка и возврат семян|G3 G5, I15 I16|
|R02, DM-R14|N02, знак и ряд U/S до порчи, пять режимов|G3, I23, исследование|
|R03, DM-R08|Оплата и разрешённая покупка подрядчика, N04 в G9|G1 G2 G8 G9, I14 I17 I20|
|R04, DM-R10|N03, реальный налог, отдельный ответ и совместность|G4 G6, I21 I22 I25 I26|
|R05, DM-R07|N04, доставленные основания и сопоставимые ряды|G7 G9, I29 I30 I32|
|R06, DM-R12|N05, окно голода, сравнение со стартом, две метрики и два горизонта|G9, I12 I27|
|R07, DM-R03|N06, возобновление посева от нуля|G5, I11 I13, исследование|
|R08, DM-R06|N07, отдельные права, старое подтверждение и точный повтор|G8, I02 I03 I31 I32|
|R09|AC15–AC18, раздельные свидетельства|G8 G9, VS5|
|R10|Пакет и отдельный выбор, истечение, WF08|G4 G6 G7, AC14, VS2 VS4 VS5|
|DM-R01|OD-02, последний спорный получатель отдельно от обхода|G3 G8, I19|
|DM-R02|Две доли Н, ноль выживших|G5, I09|
|DM-R04|OD-01, решение, предел, выпуск и предложение по отдельности|G3 G5 G7, I11 I29|
|DM-R09|Стороны и предметное основание даже при равном балансе|G1 G2 G5 G8, I07 I10 I17 I24|
|DM-R11|Промежуточный ноль и две ничьи у З|G5 G8, I13 I19|
|DM-R15|Износ при выбытии подрядчика. Отдельно основания совета, предложение Х и исполнение, данные 13, 18, 20, 29–31|G4 G6, I22 I25 I26, исследование|
|DM-R16|При равных фактических расходах отдельно эффект адресата и момента, данные 16, 23, 26–28|G1 G9, I14 I19 I20, исследование|
|DM-R13|Восстановленные связи R01 с G5 и R03 с N04 сохранены выше|G3 G5 G9, сверка указателей|

Полная обратная проверка [I01–I32](PERSISTENCE_INTEGRITY_AND_VALIDATION.md) и [ADR-001–ADR-009, TA-01–TA-05, SE-01–SE-06](PERSISTENCE_DECISION_LOG.md#baseline) не требует новой редакции нормативных определений. Реализация и испытания срезов VS1, VS2, VS3, VS4, VS5 предстоят.
