---
stage: 7
version: "1.0"
status: Approved
---

# Трассировка доменной модели 1.0

[Первоисточник](../Euforia-Architecture.md) · [Требования Stage 1](../audit/REQUIREMENTS_TRACEABILITY.md) · [Реестр GAP](../audit/GAP_ANALYSIS.md#register) · [Границы каждой строки MVP 1.0](../planning/MVP_REQUIREMENTS_TRACEABILITY.md) · [Решения](DOMAIN_DECISION_LOG.md)

## Как читать

Строка сохраняет ровно исходные GAP, статус основания, приоритет, Q, AC и VS. Согл. — согласованное направление, Вопр. — открытый вопрос источника, Рек. — рекомендация, Выв. — аналитический вывод. M — обязательно в описанных пределах, M/W — часть обязательна, остальное отложено, C — условно, W — вне MVP. Для W переход к первичной границе дан через заголовок раздела и Q. Прочерк исключает вымышленное покрытие.

Связи с D, I и G — предметное объяснение или контрольный пример по строке. Они не добавляют пар в официальный указатель AC ↔ G в конце. Для архитектурных и проверочных требований инвариант обозначает то, что следует сохранить при будущей проверке. Для WF без игровых AC действуют [организационные свидетельства](../planning/MVP_REQUIREMENTS_TRACEABILITY.md#workflow). Упоминание VS указывает опорный срез с [ограничениями зачёта](../planning/MVP_VERTICAL_SLICES.md#deps).

П1 охватывает F1, F2, F9, F10 и WF01/WF08. П2 задаёт F3–F7, П3 связывает F1, F6, F8, F9. Поправки связаны с первичными строками в [утверждённом указателе](../planning/MVP_REQUIREMENTS_TRACEABILITY.md#findings). Предметные уточнения Q06–Q09 и Q13 учитывают [OD-01–OD-04](DOMAIN_DECISION_LOG.md#owner7). [Матрица исправлений](DOMAIN_FINALIZATION_REPORT.md#matrix) связывает DM-R с проверками.


## [FR · исходные границы](../planning/MVP_REQUIREMENTS_TRACEABILITY.md#fr)

|ID|Основание|GAP|Объём|Выбор|Предмет и контроль|AC|VS|
|---|---|---|---|---|---|---|---|
|[FR01](../audit/REQUIREMENTS_TRACEABILITY.md#fr01)|Согл.|[GAP-001](../audit/GAP_ANALYSIS.md#gap-001), [GAP-002](../audit/GAP_ANALYSIS.md#gap-002)|M/W|F1 · [Q01](../planning/MVP_OPEN_QUESTIONS.md#q01)|Срок и старт [D15](DOMAIN_MODEL.md#d15) [I03](DOMAIN_INVARIANTS.md#i03) [I27](DOMAIN_INVARIANTS.md#i27) [G9](DOMAIN_VALIDATION.md#g9)|AC01, AC02|VS5|
|[FR02](../audit/REQUIREMENTS_TRACEABILITY.md#fr02)|Согл.|[GAP-002](../audit/GAP_ANALYSIS.md#gap-002), [GAP-035](../audit/GAP_ANALYSIS.md#gap-035)|M|F8 · [Q02](../planning/MVP_OPEN_QUESTIONS.md#q02)|Мандат [D12](DOMAIN_MODEL.md#d12) [I04](DOMAIN_INVARIANTS.md#i04) [I26](DOMAIN_INVARIANTS.md#i26) [G6](DOMAIN_VALIDATION.md#g6)|AC06|VS4|
|[FR03](../audit/REQUIREMENTS_TRACEABILITY.md#fr03)|Согл.|[GAP-002](../audit/GAP_ANALYSIS.md#gap-002)|M/W|F1 · [Q02](../planning/MVP_OPEN_QUESTIONS.md#q02)|Преемство [D14](DOMAIN_MODEL.md#d14) [I26](DOMAIN_INVARIANTS.md#i26) [I27](DOMAIN_INVARIANTS.md#i27) [G6](DOMAIN_VALIDATION.md#g6) [G9](DOMAIN_VALIDATION.md#g9)|AC01, AC06|VS4, VS5|
|[FR04](../audit/REQUIREMENTS_TRACEABILITY.md#fr04)|Согл.|[GAP-002](../audit/GAP_ANALYSIS.md#gap-002)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[FR05](../audit/REQUIREMENTS_TRACEABILITY.md#fr05)|Согл.|[GAP-001](../audit/GAP_ANALYSIS.md#gap-001), [GAP-002](../audit/GAP_ANALYSIS.md#gap-002)|M/W|F1 · [Q01](../planning/MVP_OPEN_QUESTIONS.md#q01)|Итог [D15](DOMAIN_MODEL.md#d15) [I27](DOMAIN_INVARIANTS.md#i27) [G9](DOMAIN_VALIDATION.md#g9)|AC01, AC18|VS5|
|[FR06](../audit/REQUIREMENTS_TRACEABILITY.md#fr06)|Согл.|[GAP-003](../audit/GAP_ANALYSIS.md#gap-003), [GAP-009](../audit/GAP_ANALYSIS.md#gap-009)|M/W|F2 · [Q04](../planning/MVP_OPEN_QUESTIONS.md#q04)|Открытие [D15](DOMAIN_MODEL.md#d15) [I03](DOMAIN_INVARIANTS.md#i03) [I28](DOMAIN_INVARIANTS.md#i28) [G8](DOMAIN_VALIDATION.md#g8)|AC01, AC10|VS1, VS5|
|[FR07](../audit/REQUIREMENTS_TRACEABILITY.md#fr07)|Согл.|[GAP-003](../audit/GAP_ANALYSIS.md#gap-003), [GAP-011](../audit/GAP_ANALYSIS.md#gap-011)|M/W|F2 · [Q04](../planning/MVP_OPEN_QUESTIONS.md#q04)|Пропуск [D13](DOMAIN_MODEL.md#d13) [I25](DOMAIN_INVARIANTS.md#i25) [I28](DOMAIN_INVARIANTS.md#i28) [G6](DOMAIN_VALIDATION.md#g6) [G8](DOMAIN_VALIDATION.md#g8)|AC06, AC10|VS4|
|[FR08](../audit/REQUIREMENTS_TRACEABILITY.md#fr08)|Согл.|[GAP-019](../audit/GAP_ANALYSIS.md#gap-019)|W|[Q16](../planning/MVP_OPEN_QUESTIONS.md#q16)|—|—|—|
|[FR09](../audit/REQUIREMENTS_TRACEABILITY.md#fr09)|Согл.|[GAP-018](../audit/GAP_ANALYSIS.md#gap-018)|M/W|F1 · [Q01](../planning/MVP_OPEN_QUESTIONS.md#q01)|Редакция [D15](DOMAIN_MODEL.md#d15) [I02](DOMAIN_INVARIANTS.md#i02) [I32](DOMAIN_INVARIANTS.md#i32) [G9](DOMAIN_VALIDATION.md#g9)|AC01, AC14|VS5|
|[FR10](../audit/REQUIREMENTS_TRACEABILITY.md#fr10)|Вопр.|[GAP-001](../audit/GAP_ANALYSIS.md#gap-001)|M|F1 · [Q01](../planning/MVP_OPEN_QUESTIONS.md#q01)|Развилка [D15](DOMAIN_MODEL.md#d15) [I27](DOMAIN_INVARIANTS.md#i27) [I29](DOMAIN_INVARIANTS.md#i29) [G9](DOMAIN_VALIDATION.md#g9)|AC01, AC02, AC18|VS5|

## [DR · исходные границы](../planning/MVP_REQUIREMENTS_TRACEABILITY.md#dr)

|ID|Основание|GAP|Объём|Выбор|Предмет и контроль|AC|VS|
|---|---|---|---|---|---|---|---|
|[DR01](../audit/REQUIREMENTS_TRACEABILITY.md#dr01)|Согл.|[GAP-019](../audit/GAP_ANALYSIS.md#gap-019)|M/W|F5 · [Q01](../planning/MVP_OPEN_QUESTIONS.md#q01)|Путь [D07](DOMAIN_MODEL.md#d07) [I18](DOMAIN_INVARIANTS.md#i18) [G3](DOMAIN_VALIDATION.md#g3)|AC04|VS3|
|[DR02](../audit/REQUIREMENTS_TRACEABILITY.md#dr02)|Согл.|[GAP-020](../audit/GAP_ANALYSIS.md#gap-020)|M/W|F4 · [Q03](../planning/MVP_OPEN_QUESTIONS.md#q03)|Погода [D04](DOMAIN_MODEL.md#d04) [I11](DOMAIN_INVARIANTS.md#i11) [G5](DOMAIN_VALIDATION.md#g5)|AC03|VS2|
|[DR03](../audit/REQUIREMENTS_TRACEABILITY.md#dr03)|Согл.|[GAP-021](../audit/GAP_ANALYSIS.md#gap-021)|M/W|F7 · [Q03](../planning/MVP_OPEN_QUESTIONS.md#q03)|Ремонт [D08](DOMAIN_MODEL.md#d08) [D12](DOMAIN_MODEL.md#d12) [I18](DOMAIN_INVARIANTS.md#i18) [I24](DOMAIN_INVARIANTS.md#i24) [G2](DOMAIN_VALIDATION.md#g2) [G3](DOMAIN_VALIDATION.md#g3)|AC04, AC10|VS3|
|[DR04](../audit/REQUIREMENTS_TRACEABILITY.md#dr04)|Согл.|[GAP-021](../audit/GAP_ANALYSIS.md#gap-021)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR05](../audit/REQUIREMENTS_TRACEABILITY.md#dr05)|Согл.|[GAP-020](../audit/GAP_ANALYSIS.md#gap-020)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR06](../audit/REQUIREMENTS_TRACEABILITY.md#dr06)|Согл.|[GAP-025](../audit/GAP_ANALYSIS.md#gap-025), [GAP-031](../audit/GAP_ANALYSIS.md#gap-031)|M|F5 · [Q03](../planning/MVP_OPEN_QUESTIONS.md#q03)|Обмен [D06](DOMAIN_MODEL.md#d06) [D07](DOMAIN_MODEL.md#d07) [I16](DOMAIN_INVARIANTS.md#i16) [I17](DOMAIN_INVARIANTS.md#i17) [I18](DOMAIN_INVARIANTS.md#i18) [G3](DOMAIN_VALIDATION.md#g3) [I19](DOMAIN_INVARIANTS.md#i19) [G5](DOMAIN_VALIDATION.md#g5)|AC04, AC08|VS3|
|[DR07](../audit/REQUIREMENTS_TRACEABILITY.md#dr07)|Согл.|[GAP-028](../audit/GAP_ANALYSIS.md#gap-028), [GAP-048](../audit/GAP_ANALYSIS.md#gap-048)|M/W|F4 · [Q06](../planning/MVP_OPEN_QUESTIONS.md#q06)|Выпуск [D04](DOMAIN_MODEL.md#d04) [I07](DOMAIN_INVARIANTS.md#i07) [I11](DOMAIN_INVARIANTS.md#i11) [G5](DOMAIN_VALIDATION.md#g5)|AC03, AC08|VS2|
|[DR08](../audit/REQUIREMENTS_TRACEABILITY.md#dr08)|Согл.|[GAP-026](../audit/GAP_ANALYSIS.md#gap-026)|M/W|F6 · [Q06](../planning/MVP_OPEN_QUESTIONS.md#q06)|Держатель [D01](DOMAIN_MODEL.md#d01) [D05](DOMAIN_MODEL.md#d05) [I02](DOMAIN_INVARIANTS.md#i02) [I06](DOMAIN_INVARIANTS.md#i06) [I12](DOMAIN_INVARIANTS.md#i12) [G1](DOMAIN_VALIDATION.md#g1) [G5](DOMAIN_VALIDATION.md#g5)|AC08, AC14|VS1, VS2|
|[DR09](../audit/REQUIREMENTS_TRACEABILITY.md#dr09)|Согл.|[GAP-026](../audit/GAP_ANALYSIS.md#gap-026), [GAP-032](../audit/GAP_ANALYSIS.md#gap-032)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR10](../audit/REQUIREMENTS_TRACEABILITY.md#dr10)|Согл.|[GAP-027](../audit/GAP_ANALYSIS.md#gap-027)|M/W|F3 · [Q06](../planning/MVP_OPEN_QUESTIONS.md#q06)|Труд [D03](DOMAIN_MODEL.md#d03) [I08](DOMAIN_INVARIANTS.md#i08) [G2](DOMAIN_VALIDATION.md#g2) [G5](DOMAIN_VALIDATION.md#g5)|AC03, AC08|VS2, VS3|
|[DR11](../audit/REQUIREMENTS_TRACEABILITY.md#dr11)|Согл.|[GAP-028](../audit/GAP_ANALYSIS.md#gap-028)|M/W|F4 · [Q07](../planning/MVP_OPEN_QUESTIONS.md#q07)|Посев [D04](DOMAIN_MODEL.md#d04) [D11](DOMAIN_MODEL.md#d11) [I11](DOMAIN_INVARIANTS.md#i11) [I13](DOMAIN_INVARIANTS.md#i13) [G5](DOMAIN_VALIDATION.md#g5) [D05](DOMAIN_MODEL.md#d05)|AC03|VS2|
|[DR12](../audit/REQUIREMENTS_TRACEABILITY.md#dr12)|Согл.|[GAP-028](../audit/GAP_ANALYSIS.md#gap-028)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR13](../audit/REQUIREMENTS_TRACEABILITY.md#dr13)|Согл.|[GAP-033](../audit/GAP_ANALYSIS.md#gap-033)|M/W|F6 · [Q08](../planning/MVP_OPEN_QUESTIONS.md#q08)|Сбор [D09](DOMAIN_MODEL.md#d09) [D12](DOMAIN_MODEL.md#d12) [I21](DOMAIN_INVARIANTS.md#i21) [I22](DOMAIN_INVARIANTS.md#i22) [G4](DOMAIN_VALIDATION.md#g4) [D13](DOMAIN_MODEL.md#d13)|AC05, AC06|VS4|
|[DR14](../audit/REQUIREMENTS_TRACEABILITY.md#dr14)|Согл.|[GAP-033](../audit/GAP_ANALYSIS.md#gap-033)|M/W|F6 · [Q03](../planning/MVP_OPEN_QUESTIONS.md#q03)|Казна [D08](DOMAIN_MODEL.md#d08) [D09](DOMAIN_MODEL.md#d09) [I05](DOMAIN_INVARIANTS.md#i05) [I14](DOMAIN_INVARIANTS.md#i14) [G1](DOMAIN_VALIDATION.md#g1) [G4](DOMAIN_VALIDATION.md#g4)|AC05, AC08|VS1, VS4|
|[DR15](../audit/REQUIREMENTS_TRACEABILITY.md#dr15)|Согл.|[GAP-034](../audit/GAP_ANALYSIS.md#gap-034)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR16](../audit/REQUIREMENTS_TRACEABILITY.md#dr16)|Согл.|[GAP-034](../audit/GAP_ANALYSIS.md#gap-034)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR17](../audit/REQUIREMENTS_TRACEABILITY.md#dr17)|Согл.|[GAP-031](../audit/GAP_ANALYSIS.md#gap-031)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR18](../audit/REQUIREMENTS_TRACEABILITY.md#dr18)|Согл.|[GAP-022](../audit/GAP_ANALYSIS.md#gap-022)|M/W|F3 · [Q06](../planning/MVP_OPEN_QUESTIONS.md#q06)|Жители [D03](DOMAIN_MODEL.md#d03) [I09](DOMAIN_INVARIANTS.md#i09) [G5](DOMAIN_VALIDATION.md#g5) [D02](DOMAIN_MODEL.md#d02) [D16](DOMAIN_MODEL.md#d16)|AC03, AC08|VS2|
|[DR19](../audit/REQUIREMENTS_TRACEABILITY.md#dr19)|Согл.|[GAP-023](../audit/GAP_ANALYSIS.md#gap-023)|M/W|F3 · [Q06](../planning/MVP_OPEN_QUESTIONS.md#q06)|Положение дворов [D01](DOMAIN_MODEL.md#d01) [D03](DOMAIN_MODEL.md#d03) [I09](DOMAIN_INVARIANTS.md#i09) [I14](DOMAIN_INVARIANTS.md#i14) [I25](DOMAIN_INVARIANTS.md#i25) [G4](DOMAIN_VALIDATION.md#g4) [G6](DOMAIN_VALIDATION.md#g6)|AC05, AC06|VS2, VS4|
|[DR20](../audit/REQUIREMENTS_TRACEABILITY.md#dr20)|Согл.|[GAP-024](../audit/GAP_ANALYSIS.md#gap-024)|W|[Q02](../planning/MVP_OPEN_QUESTIONS.md#q02)|—|—|—|
|[DR21](../audit/REQUIREMENTS_TRACEABILITY.md#dr21)|Согл.|[GAP-022](../audit/GAP_ANALYSIS.md#gap-022)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR22](../audit/REQUIREMENTS_TRACEABILITY.md#dr22)|Согл.|[GAP-024](../audit/GAP_ANALYSIS.md#gap-024), [GAP-048](../audit/GAP_ANALYSIS.md#gap-048)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR23](../audit/REQUIREMENTS_TRACEABILITY.md#dr23)|Согл.|[GAP-054](../audit/GAP_ANALYSIS.md#gap-054)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR24](../audit/REQUIREMENTS_TRACEABILITY.md#dr24)|Согл.|[GAP-023](../audit/GAP_ANALYSIS.md#gap-023)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR25](../audit/REQUIREMENTS_TRACEABILITY.md#dr25)|Согл.|[GAP-023](../audit/GAP_ANALYSIS.md#gap-023)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR26](../audit/REQUIREMENTS_TRACEABILITY.md#dr26)|Согл.|[GAP-054](../audit/GAP_ANALYSIS.md#gap-054)|M/W|F6 · [Q03](../planning/MVP_OPEN_QUESTIONS.md#q03)|Закупка [D08](DOMAIN_MODEL.md#d08) [I20](DOMAIN_INVARIANTS.md#i20) [G1](DOMAIN_VALIDATION.md#g1) [G2](DOMAIN_VALIDATION.md#g2)|AC02, AC05, AC08|VS1, VS3, VS4, VS5|
|[DR27](../audit/REQUIREMENTS_TRACEABILITY.md#dr27)|Согл.|[GAP-054](../audit/GAP_ANALYSIS.md#gap-054)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR28](../audit/REQUIREMENTS_TRACEABILITY.md#dr28)|Согл.|[GAP-035](../audit/GAP_ANALYSIS.md#gap-035)|M/W|F8 · [Q08](../planning/MVP_OPEN_QUESTIONS.md#q08)|Согласие [D12](DOMAIN_MODEL.md#d12) [I04](DOMAIN_INVARIANTS.md#i04) [I22](DOMAIN_INVARIANTS.md#i22) [G4](DOMAIN_VALIDATION.md#g4) [G6](DOMAIN_VALIDATION.md#g6)|AC06|VS4|
|[DR29](../audit/REQUIREMENTS_TRACEABILITY.md#dr29)|Согл.|[GAP-037](../audit/GAP_ANALYSIS.md#gap-037)|M/W|F8 · [Q02](../planning/MVP_OPEN_QUESTIONS.md#q02)|Признание [D13](DOMAIN_MODEL.md#d13) [D14](DOMAIN_MODEL.md#d14) [I25](DOMAIN_INVARIANTS.md#i25) [I26](DOMAIN_INVARIANTS.md#i26) [G4](DOMAIN_VALIDATION.md#g4) [G6](DOMAIN_VALIDATION.md#g6)|AC01, AC06|VS4, VS5|
|[DR30](../audit/REQUIREMENTS_TRACEABILITY.md#dr30)|Согл.|[GAP-035](../audit/GAP_ANALYSIS.md#gap-035), [GAP-037](../audit/GAP_ANALYSIS.md#gap-037)|W|[Q08](../planning/MVP_OPEN_QUESTIONS.md#q08)|—|—|—|
|[DR31](../audit/REQUIREMENTS_TRACEABILITY.md#dr31)|Согл.|[GAP-036](../audit/GAP_ANALYSIS.md#gap-036)|M/W|F8 · [Q08](../planning/MVP_OPEN_QUESTIONS.md#q08)|Норма [D12](DOMAIN_MODEL.md#d12) [I22](DOMAIN_INVARIANTS.md#i22) [G4](DOMAIN_VALIDATION.md#g4) [G6](DOMAIN_VALIDATION.md#g6)|AC05, AC06|VS4|
|[DR32](../audit/REQUIREMENTS_TRACEABILITY.md#dr32)|Согл.|[GAP-035](../audit/GAP_ANALYSIS.md#gap-035)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR33](../audit/REQUIREMENTS_TRACEABILITY.md#dr33)|Согл.|[GAP-037](../audit/GAP_ANALYSIS.md#gap-037)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR34](../audit/REQUIREMENTS_TRACEABILITY.md#dr34)|Согл.|[GAP-037](../audit/GAP_ANALYSIS.md#gap-037)|M/W|F8 · [Q08](../planning/MVP_OPEN_QUESTIONS.md#q08)|Протест [D13](DOMAIN_MODEL.md#d13) [I25](DOMAIN_INVARIANTS.md#i25) [I26](DOMAIN_INVARIANTS.md#i26) [G6](DOMAIN_VALIDATION.md#g6)|AC06|VS4|
|[DR35](../audit/REQUIREMENTS_TRACEABILITY.md#dr35)|Согл.|[GAP-037](../audit/GAP_ANALYSIS.md#gap-037)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR36](../audit/REQUIREMENTS_TRACEABILITY.md#dr36)|Согл.|[GAP-038](../audit/GAP_ANALYSIS.md#gap-038)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR37](../audit/REQUIREMENTS_TRACEABILITY.md#dr37)|Согл.|[GAP-038](../audit/GAP_ANALYSIS.md#gap-038)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR38](../audit/REQUIREMENTS_TRACEABILITY.md#dr38)|Согл.|[GAP-038](../audit/GAP_ANALYSIS.md#gap-038)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR39](../audit/REQUIREMENTS_TRACEABILITY.md#dr39)|Согл.|[GAP-039](../audit/GAP_ANALYSIS.md#gap-039)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR40](../audit/REQUIREMENTS_TRACEABILITY.md#dr40)|Согл.|[GAP-040](../audit/GAP_ANALYSIS.md#gap-040)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR41](../audit/REQUIREMENTS_TRACEABILITY.md#dr41)|Рек.|[GAP-040](../audit/GAP_ANALYSIS.md#gap-040)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR42](../audit/REQUIREMENTS_TRACEABILITY.md#dr42)|Согл.|[GAP-041](../audit/GAP_ANALYSIS.md#gap-041)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR43](../audit/REQUIREMENTS_TRACEABILITY.md#dr43)|Согл.|[GAP-041](../audit/GAP_ANALYSIS.md#gap-041)|W|[Q18](../planning/MVP_OPEN_QUESTIONS.md#q18)|—|—|—|
|[DR44](../audit/REQUIREMENTS_TRACEABILITY.md#dr44)|Согл.|[GAP-030](../audit/GAP_ANALYSIS.md#gap-030)|M|F5 · [Q09](../planning/MVP_OPEN_QUESTIONS.md#q09)|Сигнал [D10](DOMAIN_MODEL.md#d10) [I23](DOMAIN_INVARIANTS.md#i23) [G1](DOMAIN_VALIDATION.md#g1) [G3](DOMAIN_VALIDATION.md#g3)|AC04|VS2, VS3|
|[DR45](../audit/REQUIREMENTS_TRACEABILITY.md#dr45)|Согл.|[GAP-029](../audit/GAP_ANALYSIS.md#gap-029)|M|F3 · [Q07](../planning/MVP_OPEN_QUESTIONS.md#q07)|Потребление [D05](DOMAIN_MODEL.md#d05) [I07](DOMAIN_INVARIANTS.md#i07) [I10](DOMAIN_INVARIANTS.md#i10) [G1](DOMAIN_VALIDATION.md#g1) [G5](DOMAIN_VALIDATION.md#g5)|AC03, AC08|VS1, VS2|

## [AR · исходные границы](../planning/MVP_REQUIREMENTS_TRACEABILITY.md#ar)

|ID|Основание|GAP|Объём|Выбор|Предмет и контроль|AC|VS|
|---|---|---|---|---|---|---|---|
|[AR01](../audit/REQUIREMENTS_TRACEABILITY.md#ar01)|Согл.|[GAP-004](../audit/GAP_ANALYSIS.md#gap-004)|M|[Q10](../planning/MVP_OPEN_QUESTIONS.md#q10)|Границы областей [I01](DOMAIN_INVARIANTS.md#i01) [G7](DOMAIN_VALIDATION.md#g7)|AC14|VS1, VS5|
|[AR02](../audit/REQUIREMENTS_TRACEABILITY.md#ar02)|Согл.|[GAP-004](../audit/GAP_ANALYSIS.md#gap-004)|M|[Q10](../planning/MVP_OPEN_QUESTIONS.md#q10)|Действие и адаптер [I01](DOMAIN_INVARIANTS.md#i01) [I04](DOMAIN_INVARIANTS.md#i04) [G7](DOMAIN_VALIDATION.md#g7) [G8](DOMAIN_VALIDATION.md#g8)|AC14|VS1, VS5|
|[AR03](../audit/REQUIREMENTS_TRACEABILITY.md#ar03)|Согл.|[GAP-004](../audit/GAP_ANALYSIS.md#gap-004), [GAP-053](../audit/GAP_ANALYSIS.md#gap-053)|M/W|F2 · [Q10](../planning/MVP_OPEN_QUESTIONS.md#q10)|Независимый ввод [I01](DOMAIN_INVARIANTS.md#i01) [I03](DOMAIN_INVARIANTS.md#i03) [G7](DOMAIN_VALIDATION.md#g7) [G8](DOMAIN_VALIDATION.md#g8)|AC13, AC14|VS1, VS5|
|[AR04](../audit/REQUIREMENTS_TRACEABILITY.md#ar04)|Согл.|[GAP-018](../audit/GAP_ANALYSIS.md#gap-018)|M|[Q12](../planning/MVP_OPEN_QUESTIONS.md#q12)|Условия [D15](DOMAIN_MODEL.md#d15) [I02](DOMAIN_INVARIANTS.md#i02) [I32](DOMAIN_INVARIANTS.md#i32) [G3](DOMAIN_VALIDATION.md#g3) [G8](DOMAIN_VALIDATION.md#g8)|AC14|VS3, VS5|
|[AR05](../audit/REQUIREMENTS_TRACEABILITY.md#ar05)|Согл.|[GAP-047](../audit/GAP_ANALYSIS.md#gap-047)|M|[Q10](../planning/MVP_OPEN_QUESTIONS.md#q10)|Решение и агрегаты [D03](DOMAIN_MODEL.md#d03) [I01](DOMAIN_INVARIANTS.md#i01) [I09](DOMAIN_INVARIANTS.md#i09) [G7](DOMAIN_VALIDATION.md#g7) [G9](DOMAIN_VALIDATION.md#g9)|AC14, AC17|VS2, VS5|
|[AR06](../audit/REQUIREMENTS_TRACEABILITY.md#ar06)|Рек.|[GAP-047](../audit/GAP_ANALYSIS.md#gap-047)|W|[Q16](../planning/MVP_OPEN_QUESTIONS.md#q16)|—|—|—|
|[AR07](../audit/REQUIREMENTS_TRACEABILITY.md#ar07)|Согл.|[GAP-005](../audit/GAP_ANALYSIS.md#gap-005)|M|[Q06](../planning/MVP_OPEN_QUESTIONS.md#q06)|Запрос [I01](DOMAIN_INVARIANTS.md#i01) [I02](DOMAIN_INVARIANTS.md#i02) [G7](DOMAIN_VALIDATION.md#g7) [G8](DOMAIN_VALIDATION.md#g8)|AC08, AC14|VS1, VS5|
|[AR08](../audit/REQUIREMENTS_TRACEABILITY.md#ar08)|Согл.|[GAP-007](../audit/GAP_ANALYSIS.md#gap-007)|M|[Q10](../planning/MVP_OPEN_QUESTIONS.md#q10)|Намерение [I01](DOMAIN_INVARIANTS.md#i01) [I04](DOMAIN_INVARIANTS.md#i04) [G7](DOMAIN_VALIDATION.md#g7)|AC07, AC14|VS1, VS4|
|[AR09](../audit/REQUIREMENTS_TRACEABILITY.md#ar09)|Согл.|[GAP-007](../audit/GAP_ANALYSIS.md#gap-007)|M|[Q10](../planning/MVP_OPEN_QUESTIONS.md#q10)|Факт [D16](DOMAIN_MODEL.md#d16) [I30](DOMAIN_INVARIANTS.md#i30) [I31](DOMAIN_INVARIANTS.md#i31) [G8](DOMAIN_VALIDATION.md#g8)|AC09|VS1, VS5|
|[AR10](../audit/REQUIREMENTS_TRACEABILITY.md#ar10)|Согл.|[GAP-007](../audit/GAP_ANALYSIS.md#gap-007), [GAP-011](../audit/GAP_ANALYSIS.md#gap-011)|M|F7, F8 · [Q09](../planning/MVP_OPEN_QUESTIONS.md#q09)|Срок [D08](DOMAIN_MODEL.md#d08) [D13](DOMAIN_MODEL.md#d13) [I28](DOMAIN_INVARIANTS.md#i28) [G2](DOMAIN_VALIDATION.md#g2) [G6](DOMAIN_VALIDATION.md#g6)|AC10|VS3, VS4|
|[AR11](../audit/REQUIREMENTS_TRACEABILITY.md#ar11)|Согл.|[GAP-008](../audit/GAP_ANALYSIS.md#gap-008)|M|[Q10](../planning/MVP_OPEN_QUESTIONS.md#q10)|Целая операция [I17](DOMAIN_INVARIANTS.md#i17) [I31](DOMAIN_INVARIANTS.md#i31) [G1](DOMAIN_VALIDATION.md#g1) [G8](DOMAIN_VALIDATION.md#g8)|AC08, AC09|VS1, VS5|
|[AR12](../audit/REQUIREMENTS_TRACEABILITY.md#ar12)|Согл.|[GAP-008](../audit/GAP_ANALYSIS.md#gap-008), [GAP-014](../audit/GAP_ANALYSIS.md#gap-014)|M|[Q10](../planning/MVP_OPEN_QUESTIONS.md#q10)|Запись факта [D16](DOMAIN_MODEL.md#d16) [I30](DOMAIN_INVARIANTS.md#i30) [I31](DOMAIN_INVARIANTS.md#i31) [G8](DOMAIN_VALIDATION.md#g8)|AC09, AC12|VS1, VS5|
|[AR13](../audit/REQUIREMENTS_TRACEABILITY.md#ar13)|Рек.|[GAP-007](../audit/GAP_ANALYSIS.md#gap-007)|W|[Q10](../planning/MVP_OPEN_QUESTIONS.md#q10)|—|—|—|
|[AR14](../audit/REQUIREMENTS_TRACEABILITY.md#ar14)|Вопр.|[GAP-004](../audit/GAP_ANALYSIS.md#gap-004)|W|[Q10](../planning/MVP_OPEN_QUESTIONS.md#q10)|—|—|—|

## [NF · исходные границы](../planning/MVP_REQUIREMENTS_TRACEABILITY.md#nf)

|ID|Основание|GAP|Объём|Выбор|Предмет и контроль|AC|VS|
|---|---|---|---|---|---|---|---|
|[NF01](../audit/REQUIREMENTS_TRACEABILITY.md#nf01)|Согл.|[GAP-013](../audit/GAP_ANALYSIS.md#gap-013)|M|F10 · [Q11](../planning/MVP_OPEN_QUESTIONS.md#q11)|Равенство [D16](DOMAIN_MODEL.md#d16) [I32](DOMAIN_INVARIANTS.md#i32) [G8](DOMAIN_VALIDATION.md#g8) [G9](DOMAIN_VALIDATION.md#g9)|AC11|VS5|
|[NF02](../audit/REQUIREMENTS_TRACEABILITY.md#nf02)|Согл.|[GAP-013](../audit/GAP_ANALYSIS.md#gap-013), [GAP-047](../audit/GAP_ANALYSIS.md#gap-047)|M|[Q11](../planning/MVP_OPEN_QUESTIONS.md#q11)|Перестановка [I19](DOMAIN_INVARIANTS.md#i19) [I32](DOMAIN_INVARIANTS.md#i32) [G3](DOMAIN_VALIDATION.md#g3) [G8](DOMAIN_VALIDATION.md#g8) [G9](DOMAIN_VALIDATION.md#g9)|AC11, AC17|VS5|
|[NF03](../audit/REQUIREMENTS_TRACEABILITY.md#nf03)|Вопр.|[GAP-048](../audit/GAP_ANALYSIS.md#gap-048)|W|[Q16](../planning/MVP_OPEN_QUESTIONS.md#q16)|—|—|—|
|[NF04](../audit/REQUIREMENTS_TRACEABILITY.md#nf04)|Согл.|[GAP-047](../audit/GAP_ANALYSIS.md#gap-047)|M|[Q14](../planning/MVP_OPEN_QUESTIONS.md#q14)|Профиль H1 [I32](DOMAIN_INVARIANTS.md#i32) [G9](DOMAIN_VALIDATION.md#g9)|AC17|VS5|
|[NF05](../audit/REQUIREMENTS_TRACEABILITY.md#nf05)|Вопр.|[GAP-046](../audit/GAP_ANALYSIS.md#gap-046)|M|[Q15](../planning/MVP_OPEN_QUESTIONS.md#q15)|Точность [D02](DOMAIN_MODEL.md#d02) [I07](DOMAIN_INVARIANTS.md#i07) [I14](DOMAIN_INVARIANTS.md#i14) [I32](DOMAIN_INVARIANTS.md#i32) [G9](DOMAIN_VALIDATION.md#g9)|AC08, AC16, AC17|VS5|
|[NF06](../audit/REQUIREMENTS_TRACEABILITY.md#nf06)|Согл.|[GAP-047](../audit/GAP_ANALYSIS.md#gap-047)|M/W|[Q10](../planning/MVP_OPEN_QUESTIONS.md#q10)|Группы [D03](DOMAIN_MODEL.md#d03) [I09](DOMAIN_INVARIANTS.md#i09) [I32](DOMAIN_INVARIANTS.md#i32) [G7](DOMAIN_VALIDATION.md#g7) [G9](DOMAIN_VALIDATION.md#g9)|AC11, AC14, AC17|VS2, VS5|
|[NF07](../audit/REQUIREMENTS_TRACEABILITY.md#nf07)|Вопр.|[GAP-013](../audit/GAP_ANALYSIS.md#gap-013)|M|[Q11](../planning/MVP_OPEN_QUESTIONS.md#q11)|Граница [D16](DOMAIN_MODEL.md#d16) [I32](DOMAIN_INVARIANTS.md#i32) [G8](DOMAIN_VALIDATION.md#g8)|AC11|VS5|

## [DA · исходные границы](../planning/MVP_REQUIREMENTS_TRACEABILITY.md#da)

|ID|Основание|GAP|Объём|Выбор|Предмет и контроль|AC|VS|
|---|---|---|---|---|---|---|---|
|[DA01](../audit/REQUIREMENTS_TRACEABILITY.md#da01)|Согл.|[GAP-005](../audit/GAP_ANALYSIS.md#gap-005)|M|[Q06](../planning/MVP_OPEN_QUESTIONS.md#q06)|Авторитетный факт [I01](DOMAIN_INVARIANTS.md#i01) [G7](DOMAIN_VALIDATION.md#g7)|AC08, AC14|VS1, VS5|
|[DA02](../audit/REQUIREMENTS_TRACEABILITY.md#da02)|Согл.|[GAP-014](../audit/GAP_ANALYSIS.md#gap-014)|M|[Q12](../planning/MVP_OPEN_QUESTIONS.md#q12)|Прошлое [D16](DOMAIN_MODEL.md#d16) [I30](DOMAIN_INVARIANTS.md#i30) [G8](DOMAIN_VALIDATION.md#g8) [G9](DOMAIN_VALIDATION.md#g9)|AC08, AC12|VS1, VS5|
|[DA03](../audit/REQUIREMENTS_TRACEABILITY.md#da03)|Согл.|[GAP-006](../audit/GAP_ANALYSIS.md#gap-006)|M|[Q06](../planning/MVP_OPEN_QUESTIONS.md#q06)|Ссылка [D01](DOMAIN_MODEL.md#d01) [I02](DOMAIN_INVARIANTS.md#i02) [G6](DOMAIN_VALIDATION.md#g6) [G8](DOMAIN_VALIDATION.md#g8)|AC08, AC12|VS1, VS5|
|[DA04](../audit/REQUIREMENTS_TRACEABILITY.md#da04)|Согл.|[GAP-014](../audit/GAP_ANALYSIS.md#gap-014)|M|F10 · [Q12](../planning/MVP_OPEN_QUESTIONS.md#q12)|Свидетельство [D16](DOMAIN_MODEL.md#d16) [I30](DOMAIN_INVARIANTS.md#i30) [I31](DOMAIN_INVARIANTS.md#i31) [G8](DOMAIN_VALIDATION.md#g8)|AC09, AC12|VS1, VS5|
|[DA05](../audit/REQUIREMENTS_TRACEABILITY.md#da05)|Согл.|[GAP-041](../audit/GAP_ANALYSIS.md#gap-041)|M|F9 · [Q13](../planning/MVP_OPEN_QUESTIONS.md#q13)|Знание [I29](DOMAIN_INVARIANTS.md#i29) [G7](DOMAIN_VALIDATION.md#g7) [G9](DOMAIN_VALIDATION.md#g9) [I30](DOMAIN_INVARIANTS.md#i30)|AC07, AC11|VS2, VS4|
|[DA06](../audit/REQUIREMENTS_TRACEABILITY.md#da06)|Согл.|[GAP-048](../audit/GAP_ANALYSIS.md#gap-048)|W|[Q16](../planning/MVP_OPEN_QUESTIONS.md#q16)|—|—|—|
|[DA07](../audit/REQUIREMENTS_TRACEABILITY.md#da07)|Согл.|[GAP-018](../audit/GAP_ANALYSIS.md#gap-018)|M/W|F1 · [Q12](../planning/MVP_OPEN_QUESTIONS.md#q12)|Старт [D15](DOMAIN_MODEL.md#d15) [I02](DOMAIN_INVARIANTS.md#i02) [I27](DOMAIN_INVARIANTS.md#i27) [G9](DOMAIN_VALIDATION.md#g9)|AC01, AC14|VS5|
|[DA08](../audit/REQUIREMENTS_TRACEABILITY.md#da08)|Согл.|[GAP-015](../audit/GAP_ANALYSIS.md#gap-015), [GAP-017](../audit/GAP_ANALYSIS.md#gap-017)|M|F10 · [Q12](../planning/MVP_OPEN_QUESTIONS.md#q12)|Ожидание [D16](DOMAIN_MODEL.md#d16) [I28](DOMAIN_INVARIANTS.md#i28) [I32](DOMAIN_INVARIANTS.md#i32) [G8](DOMAIN_VALIDATION.md#g8)|AC12|VS3, VS5|
|[DA09](../audit/REQUIREMENTS_TRACEABILITY.md#da09)|Согл.|[GAP-017](../audit/GAP_ANALYSIS.md#gap-017)|M/W|[Q12](../planning/MVP_OPEN_QUESTIONS.md#q12)|Перенос [D16](DOMAIN_MODEL.md#d16) [I02](DOMAIN_INVARIANTS.md#i02) [I32](DOMAIN_INVARIANTS.md#i32) [G8](DOMAIN_VALIDATION.md#g8)|AC12|VS5|
|[DA10](../audit/REQUIREMENTS_TRACEABILITY.md#da10)|Согл.|[GAP-016](../audit/GAP_ANALYSIS.md#gap-016)|M|F10 · [Q12](../planning/MVP_OPEN_QUESTIONS.md#q12)|Принятые входы [D16](DOMAIN_MODEL.md#d16) [I03](DOMAIN_INVARIANTS.md#i03) [I32](DOMAIN_INVARIANTS.md#i32) [G8](DOMAIN_VALIDATION.md#g8) [G9](DOMAIN_VALIDATION.md#g9) [D01](DOMAIN_MODEL.md#d01)|AC11, AC12|VS1, VS5|
|[DA11](../audit/REQUIREMENTS_TRACEABILITY.md#da11)|Рек.|[GAP-018](../audit/GAP_ANALYSIS.md#gap-018)|W|[Q12](../planning/MVP_OPEN_QUESTIONS.md#q12)|—|—|—|
|[DA12](../audit/REQUIREMENTS_TRACEABILITY.md#da12)|Рек.|[GAP-015](../audit/GAP_ANALYSIS.md#gap-015)|W|[Q12](../planning/MVP_OPEN_QUESTIONS.md#q12)|—|—|—|
|[DA13](../audit/REQUIREMENTS_TRACEABILITY.md#da13)|Вопр.|[GAP-018](../audit/GAP_ANALYSIS.md#gap-018)|M|[Q12](../planning/MVP_OPEN_QUESTIONS.md#q12)|Содержание редакции [D15](DOMAIN_MODEL.md#d15) [I02](DOMAIN_INVARIANTS.md#i02) [I32](DOMAIN_INVARIANTS.md#i32) [G3](DOMAIN_VALIDATION.md#g3) [G8](DOMAIN_VALIDATION.md#g8)|AC12, AC14|VS3, VS5|
|[DA14](../audit/REQUIREMENTS_TRACEABILITY.md#da14)|Выв.|[GAP-006](../audit/GAP_ANALYSIS.md#gap-006)|M/W|[Q06](../planning/MVP_OPEN_QUESTIONS.md#q06)|Завершение [D01](DOMAIN_MODEL.md#d01) [I02](DOMAIN_INVARIANTS.md#i02) [I12](DOMAIN_INVARIANTS.md#i12) [I28](DOMAIN_INVARIANTS.md#i28) [G5](DOMAIN_VALIDATION.md#g5) [G8](DOMAIN_VALIDATION.md#g8)|AC08, AC10, AC12|VS4, VS5|

## [SI · исходные границы](../planning/MVP_REQUIREMENTS_TRACEABILITY.md#si)

|ID|Основание|GAP|Объём|Выбор|Предмет и контроль|AC|VS|
|---|---|---|---|---|---|---|---|
|[SI01](../audit/REQUIREMENTS_TRACEABILITY.md#si01)|Согл.|[GAP-009](../audit/GAP_ANALYSIS.md#gap-009)|M|F2 · [Q04](../planning/MVP_OPEN_QUESTIONS.md#q04)|Год [D15](DOMAIN_MODEL.md#d15) [I03](DOMAIN_INVARIANTS.md#i03) [G8](DOMAIN_VALIDATION.md#g8) [G9](DOMAIN_VALIDATION.md#g9)|AC01, AC10|VS1, VS5|
|[SI02](../audit/REQUIREMENTS_TRACEABILITY.md#si02)|Согл.|[GAP-010](../audit/GAP_ANALYSIS.md#gap-010)|M/W|[Q09](../planning/MVP_OPEN_QUESTIONS.md#q09)|Момент эффекта [I28](DOMAIN_INVARIANTS.md#i28) [G2](DOMAIN_VALIDATION.md#g2) [G8](DOMAIN_VALIDATION.md#g8)|AC10|VS3, VS5|
|[SI03](../audit/REQUIREMENTS_TRACEABILITY.md#si03)|Согл.|[GAP-010](../audit/GAP_ANALYSIS.md#gap-010)|M/W|[Q09](../planning/MVP_OPEN_QUESTIONS.md#q09)|Лаги [I28](DOMAIN_INVARIANTS.md#i28) [I32](DOMAIN_INVARIANTS.md#i32) [G2](DOMAIN_VALIDATION.md#g2) [G8](DOMAIN_VALIDATION.md#g8)|AC10, AC11|VS3, VS5|
|[SI04](../audit/REQUIREMENTS_TRACEABILITY.md#si04)|Рек.|[GAP-010](../audit/GAP_ANALYSIS.md#gap-010)|W|[Q09](../planning/MVP_OPEN_QUESTIONS.md#q09)|—|—|—|
|[SI05](../audit/REQUIREMENTS_TRACEABILITY.md#si05)|Согл.|[GAP-011](../audit/GAP_ANALYSIS.md#gap-011)|M|F8 · [Q09](../planning/MVP_OPEN_QUESTIONS.md#q09)|Ответ [D13](DOMAIN_MODEL.md#d13) [I25](DOMAIN_INVARIANTS.md#i25) [I28](DOMAIN_INVARIANTS.md#i28) [G6](DOMAIN_VALIDATION.md#g6) [G8](DOMAIN_VALIDATION.md#g8)|AC06, AC10|VS3, VS4|
|[SI06](../audit/REQUIREMENTS_TRACEABILITY.md#si06)|Согл.|[GAP-012](../audit/GAP_ANALYSIS.md#gap-012)|M|F10 · [Q11](../planning/MVP_OPEN_QUESTIONS.md#q11)|Контроль входов [D16](DOMAIN_MODEL.md#d16) [I31](DOMAIN_INVARIANTS.md#i31) [I32](DOMAIN_INVARIANTS.md#i32) [G8](DOMAIN_VALIDATION.md#g8) [G9](DOMAIN_VALIDATION.md#g9)|AC09, AC11, AC12|VS2, VS5|
|[SI07](../audit/REQUIREMENTS_TRACEABILITY.md#si07)|Рек.|[GAP-012](../audit/GAP_ANALYSIS.md#gap-012)|C|[Q11](../planning/MVP_OPEN_QUESTIONS.md#q11)|Изоляция при выборе C3 [I32](DOMAIN_INVARIANTS.md#i32) [G9](DOMAIN_VALIDATION.md#g9)|AC11|VS5|
|[SI08](../audit/REQUIREMENTS_TRACEABILITY.md#si08)|Согл.|[GAP-010](../audit/GAP_ANALYSIS.md#gap-010), [GAP-013](../audit/GAP_ANALYSIS.md#gap-013), [GAP-047](../audit/GAP_ANALYSIS.md#gap-047)|M/W|[Q11](../planning/MVP_OPEN_QUESTIONS.md#q11)|Порядок [D07](DOMAIN_MODEL.md#d07) [I19](DOMAIN_INVARIANTS.md#i19) [I32](DOMAIN_INVARIANTS.md#i32) [G3](DOMAIN_VALIDATION.md#g3) [G8](DOMAIN_VALIDATION.md#g8)|AC11|VS5|
|[SI09](../audit/REQUIREMENTS_TRACEABILITY.md#si09)|Согл.|[GAP-025](../audit/GAP_ANALYSIS.md#gap-025), [GAP-029](../audit/GAP_ANALYSIS.md#gap-029)|M|[Q07](../planning/MVP_OPEN_QUESTIONS.md#q07)|Движение [D04](DOMAIN_MODEL.md#d04) [D05](DOMAIN_MODEL.md#d05) [I06](DOMAIN_INVARIANTS.md#i06) [I07](DOMAIN_INVARIANTS.md#i07) [I13](DOMAIN_INVARIANTS.md#i13) [G1](DOMAIN_VALIDATION.md#g1) [G2](DOMAIN_VALIDATION.md#g2) [G5](DOMAIN_VALIDATION.md#g5) [I17](DOMAIN_INVARIANTS.md#i17)|AC03, AC08|VS1, VS2, VS3|
|[SI10](../audit/REQUIREMENTS_TRACEABILITY.md#si10)|Согл.|[GAP-032](../audit/GAP_ANALYSIS.md#gap-032)|M|[Q07](../planning/MVP_OPEN_QUESTIONS.md#q07)|Деньги [D06](DOMAIN_MODEL.md#d06) [D09](DOMAIN_MODEL.md#d09) [I14](DOMAIN_INVARIANTS.md#i14) [I15](DOMAIN_INVARIANTS.md#i15) [I21](DOMAIN_INVARIANTS.md#i21) [G1](DOMAIN_VALIDATION.md#g1) [G3](DOMAIN_VALIDATION.md#g3) [G4](DOMAIN_VALIDATION.md#g4) [I16](DOMAIN_INVARIANTS.md#i16) [G5](DOMAIN_VALIDATION.md#g5) [G8](DOMAIN_VALIDATION.md#g8)|AC05, AC08|VS1, VS3, VS4|
|[SI11](../audit/REQUIREMENTS_TRACEABILITY.md#si11)|Выв.|[GAP-022](../audit/GAP_ANALYSIS.md#gap-022)|M|[Q06](../planning/MVP_OPEN_QUESTIONS.md#q06)|Состав [D03](DOMAIN_MODEL.md#d03) [I09](DOMAIN_INVARIANTS.md#i09) [G5](DOMAIN_VALIDATION.md#g5) [D02](DOMAIN_MODEL.md#d02)|AC03, AC08|VS2|
|[SI12](../audit/REQUIREMENTS_TRACEABILITY.md#si12)|Вопр.|[GAP-009](../audit/GAP_ANALYSIS.md#gap-009), [GAP-010](../audit/GAP_ANALYSIS.md#gap-010)|M|F2 · [Q09](../planning/MVP_OPEN_QUESTIONS.md#q09)|Видимость [D06](DOMAIN_MODEL.md#d06) [I03](DOMAIN_INVARIANTS.md#i03) [I15](DOMAIN_INVARIANTS.md#i15) [I28](DOMAIN_INVARIANTS.md#i28) [G3](DOMAIN_VALIDATION.md#g3) [G8](DOMAIN_VALIDATION.md#g8) [I16](DOMAIN_INVARIANTS.md#i16) [G5](DOMAIN_VALIDATION.md#g5)|AC01, AC10|VS1, VS5|
|[SI13](../audit/REQUIREMENTS_TRACEABILITY.md#si13)|Вопр.|[GAP-031](../audit/GAP_ANALYSIS.md#gap-031)|W|[Q05](../planning/MVP_OPEN_QUESTIONS.md#q05)|—|—|—|
|[SI14](../audit/REQUIREMENTS_TRACEABILITY.md#si14)|Вопр.|[GAP-008](../audit/GAP_ANALYSIS.md#gap-008)|M|[Q10](../planning/MVP_OPEN_QUESTIONS.md#q10)|Отказ [I31](DOMAIN_INVARIANTS.md#i31) [G8](DOMAIN_VALIDATION.md#g8)|AC09|VS1, VS5|
|[SI15](../audit/REQUIREMENTS_TRACEABILITY.md#si15)|Вопр.|[GAP-025](../audit/GAP_ANALYSIS.md#gap-025), [GAP-032](../audit/GAP_ANALYSIS.md#gap-032), [GAP-046](../audit/GAP_ANALYSIS.md#gap-046)|M|[Q07](../planning/MVP_OPEN_QUESTIONS.md#q07)|Округление [D02](DOMAIN_MODEL.md#d02) [D07](DOMAIN_MODEL.md#d07) [D09](DOMAIN_MODEL.md#d09) [I13](DOMAIN_INVARIANTS.md#i13) [I19](DOMAIN_INVARIANTS.md#i19) [I21](DOMAIN_INVARIANTS.md#i21) [G3](DOMAIN_VALIDATION.md#g3) [G4](DOMAIN_VALIDATION.md#g4) [G5](DOMAIN_VALIDATION.md#g5) [G9](DOMAIN_VALIDATION.md#g9) [D16](DOMAIN_MODEL.md#d16) [I09](DOMAIN_INVARIANTS.md#i09)|AC08, AC17|VS1, VS5|

## [AI · исходные границы](../planning/MVP_REQUIREMENTS_TRACEABILITY.md#ai)

|ID|Основание|GAP|Объём|Выбор|Предмет и контроль|AC|VS|
|---|---|---|---|---|---|---|---|
|[AI01](../audit/REQUIREMENTS_TRACEABILITY.md#ai01)|Согл.|[GAP-042](../audit/GAP_ANALYSIS.md#gap-042)|M/W|F9 · [Q13](../planning/MVP_OPEN_QUESTIONS.md#q13)|Выбор [D06](DOMAIN_MODEL.md#d06) [D12](DOMAIN_MODEL.md#d12) [I29](DOMAIN_INVARIANTS.md#i29) [G7](DOMAIN_VALIDATION.md#g7) [D04](DOMAIN_MODEL.md#d04) [D05](DOMAIN_MODEL.md#d05)|AC07|VS2, VS4|
|[AI02](../audit/REQUIREMENTS_TRACEABILITY.md#ai02)|Согл.|[GAP-042](../audit/GAP_ANALYSIS.md#gap-042), [GAP-041](../audit/GAP_ANALYSIS.md#gap-041)|M|[Q13](../planning/MVP_OPEN_QUESTIONS.md#q13)|Наблюдение [I04](DOMAIN_INVARIANTS.md#i04) [I29](DOMAIN_INVARIANTS.md#i29) [G7](DOMAIN_VALIDATION.md#g7) [D16](DOMAIN_MODEL.md#d16)|AC07, AC14|VS2, VS4|
|[AI03](../audit/REQUIREMENTS_TRACEABILITY.md#ai03)|Согл.|[GAP-042](../audit/GAP_ANALYSIS.md#gap-042)|M|[Q04](../planning/MVP_OPEN_QUESTIONS.md#q04)|Без сети [D16](DOMAIN_MODEL.md#d16) [I32](DOMAIN_INVARIANTS.md#i32) [G7](DOMAIN_VALIDATION.md#g7) [G8](DOMAIN_VALIDATION.md#g8) [G9](DOMAIN_VALIDATION.md#g9)|AC13|VS5|
|[AI04](../audit/REQUIREMENTS_TRACEABILITY.md#ai04)|Рек.|[GAP-042](../audit/GAP_ANALYSIS.md#gap-042)|W|[Q17](../planning/MVP_OPEN_QUESTIONS.md#q17)|—|—|—|
|[AI05](../audit/REQUIREMENTS_TRACEABILITY.md#ai05)|Согл.|[GAP-043](../audit/GAP_ANALYSIS.md#gap-043), [GAP-007](../audit/GAP_ANALYSIS.md#gap-007)|M/W|[Q08](../planning/MVP_OPEN_QUESTIONS.md#q08)|Реакция [D13](DOMAIN_MODEL.md#d13) [I10](DOMAIN_INVARIANTS.md#i10) [I25](DOMAIN_INVARIANTS.md#i25) [G5](DOMAIN_VALIDATION.md#g5) [G6](DOMAIN_VALIDATION.md#g6)|AC03, AC06|VS2, VS4|
|[AI06](../audit/REQUIREMENTS_TRACEABILITY.md#ai06)|Согл.|[GAP-043](../audit/GAP_ANALYSIS.md#gap-043)|W|[Q17](../planning/MVP_OPEN_QUESTIONS.md#q17)|—|—|—|
|[AI07](../audit/REQUIREMENTS_TRACEABILITY.md#ai07)|Согл.|[GAP-016](../audit/GAP_ANALYSIS.md#gap-016), [GAP-043](../audit/GAP_ANALYSIS.md#gap-043)|W|[Q17](../planning/MVP_OPEN_QUESTIONS.md#q17)|—|—|—|
|[AI08](../audit/REQUIREMENTS_TRACEABILITY.md#ai08)|Согл.|[GAP-043](../audit/GAP_ANALYSIS.md#gap-043)|W|[Q17](../planning/MVP_OPEN_QUESTIONS.md#q17)|—|—|—|
|[AI09](../audit/REQUIREMENTS_TRACEABILITY.md#ai09)|Рек.|[GAP-043](../audit/GAP_ANALYSIS.md#gap-043), [GAP-044](../audit/GAP_ANALYSIS.md#gap-044)|W|[Q17](../planning/MVP_OPEN_QUESTIONS.md#q17)|—|—|—|
|[AI10](../audit/REQUIREMENTS_TRACEABILITY.md#ai10)|Согл.|[GAP-051](../audit/GAP_ANALYSIS.md#gap-051)|M|[Q14](../planning/MVP_OPEN_QUESTIONS.md#q14)|Изоляция средств [I32](DOMAIN_INVARIANTS.md#i32) [G9](DOMAIN_VALIDATION.md#g9)|AC13|VS5|
|[AI11](../audit/REQUIREMENTS_TRACEABILITY.md#ai11)|Согл.|[GAP-042](../audit/GAP_ANALYSIS.md#gap-042)|M|F9 · [Q04](../planning/MVP_OPEN_QUESTIONS.md#q04)|Самостоятельность [D04](DOMAIN_MODEL.md#d04) [D12](DOMAIN_MODEL.md#d12) [I29](DOMAIN_INVARIANTS.md#i29) [G7](DOMAIN_VALIDATION.md#g7)|AC07|VS2, VS4|

## [KE · исходные границы](../planning/MVP_REQUIREMENTS_TRACEABILITY.md#ke)

|ID|Основание|GAP|Объём|Выбор|Предмет и контроль|AC|VS|
|---|---|---|---|---|---|---|---|
|[KE01](../audit/REQUIREMENTS_TRACEABILITY.md#ke01)|Согл.|[GAP-044](../audit/GAP_ANALYSIS.md#gap-044)|W|[Q17](../planning/MVP_OPEN_QUESTIONS.md#q17)|—|—|—|
|[KE02](../audit/REQUIREMENTS_TRACEABILITY.md#ke02)|Согл.|[GAP-044](../audit/GAP_ANALYSIS.md#gap-044), [GAP-041](../audit/GAP_ANALYSIS.md#gap-041)|W|[Q17](../planning/MVP_OPEN_QUESTIONS.md#q17)|—|—|—|
|[KE03](../audit/REQUIREMENTS_TRACEABILITY.md#ke03)|Согл.|[GAP-045](../audit/GAP_ANALYSIS.md#gap-045)|W|[Q17](../planning/MVP_OPEN_QUESTIONS.md#q17)|—|—|—|
|[KE04](../audit/REQUIREMENTS_TRACEABILITY.md#ke04)|Рек.|[GAP-045](../audit/GAP_ANALYSIS.md#gap-045)|W|[Q17](../planning/MVP_OPEN_QUESTIONS.md#q17)|—|—|—|
|[KE05](../audit/REQUIREMENTS_TRACEABILITY.md#ke05)|Выв.|[GAP-044](../audit/GAP_ANALYSIS.md#gap-044), [GAP-045](../audit/GAP_ANALYSIS.md#gap-045)|W|[Q17](../planning/MVP_OPEN_QUESTIONS.md#q17)|—|—|—|

## [TE · исходные границы](../planning/MVP_REQUIREMENTS_TRACEABILITY.md#te)

|ID|Основание|GAP|Объём|Выбор|Предмет и контроль|AC|VS|
|---|---|---|---|---|---|---|---|
|[TE01](../audit/REQUIREMENTS_TRACEABILITY.md#te01)|Согл.|[GAP-049](../audit/GAP_ANALYSIS.md#gap-049)|M|[Q15](../planning/MVP_OPEN_QUESTIONS.md#q15)|Набор свидетельств [I31](DOMAIN_INVARIANTS.md#i31) [I32](DOMAIN_INVARIANTS.md#i32) [G8](DOMAIN_VALIDATION.md#g8) [G9](DOMAIN_VALIDATION.md#g9)|AC15, AC16|VS1, VS5|
|[TE02](../audit/REQUIREMENTS_TRACEABILITY.md#te02)|Согл.|[GAP-049](../audit/GAP_ANALYSIS.md#gap-049)|M|[Q12](../planning/MVP_OPEN_QUESTIONS.md#q12)|Сверка [D16](DOMAIN_MODEL.md#d16) [I02](DOMAIN_INVARIANTS.md#i02) [I07](DOMAIN_INVARIANTS.md#i07) [I09](DOMAIN_INVARIANTS.md#i09) [I14](DOMAIN_INVARIANTS.md#i14) [I31](DOMAIN_INVARIANTS.md#i31) [G5](DOMAIN_VALIDATION.md#g5) [G8](DOMAIN_VALIDATION.md#g8)|AC08, AC09, AC12|VS1, VS5|
|[TE03](../audit/REQUIREMENTS_TRACEABILITY.md#te03)|Согл.|[GAP-049](../audit/GAP_ANALYSIS.md#gap-049)|M|[Q11](../planning/MVP_OPEN_QUESTIONS.md#q11)|Повтор [D16](DOMAIN_MODEL.md#d16) [I32](DOMAIN_INVARIANTS.md#i32) [G8](DOMAIN_VALIDATION.md#g8) [G9](DOMAIN_VALIDATION.md#g9)|AC11, AC13, AC15|VS5|
|[TE04](../audit/REQUIREMENTS_TRACEABILITY.md#te04)|Согл.|[GAP-046](../audit/GAP_ANALYSIS.md#gap-046), [GAP-050](../audit/GAP_ANALYSIS.md#gap-050)|M|[Q15](../planning/MVP_OPEN_QUESTIONS.md#q15)|Измерения H1 [I32](DOMAIN_INVARIANTS.md#i32) [G9](DOMAIN_VALIDATION.md#g9)|AC16, AC17|VS5|
|[TE05](../audit/REQUIREMENTS_TRACEABILITY.md#te05)|Согл.|[GAP-050](../audit/GAP_ANALYSIS.md#gap-050)|M|[Q15](../planning/MVP_OPEN_QUESTIONS.md#q15)|Изоляция диагностики [I29](DOMAIN_INVARIANTS.md#i29) [I32](DOMAIN_INVARIANTS.md#i32) [G7](DOMAIN_VALIDATION.md#g7) [G8](DOMAIN_VALIDATION.md#g8) [G9](DOMAIN_VALIDATION.md#g9)|AC11, AC15, AC17|VS1, VS5|
|[TE06](../audit/REQUIREMENTS_TRACEABILITY.md#te06)|Выв.|[GAP-049](../audit/GAP_ANALYSIS.md#gap-049), [GAP-053](../audit/GAP_ANALYSIS.md#gap-053)|M|[Q14](../planning/MVP_OPEN_QUESTIONS.md#q14)|Конечный запуск [I03](DOMAIN_INVARIANTS.md#i03) [I32](DOMAIN_INVARIANTS.md#i32) [G7](DOMAIN_VALIDATION.md#g7) [G9](DOMAIN_VALIDATION.md#g9)|AC13, AC15|VS1, VS5|

## [WF · исходные границы](../planning/MVP_REQUIREMENTS_TRACEABILITY.md#wf)

|ID|Основание|GAP|Объём|Выбор|Предмет и контроль|AC|VS|
|---|---|---|---|---|---|---|---|
|[WF01](../audit/REQUIREMENTS_TRACEABILITY.md#wf01)|Согл.|[GAP-051](../audit/GAP_ANALYSIS.md#gap-051)|M/W|[Q01](../planning/MVP_OPEN_QUESTIONS.md#q01)|Границы полномочий Stage 4|—|—|
|[WF02](../audit/REQUIREMENTS_TRACEABILITY.md#wf02)|Согл.|[GAP-051](../audit/GAP_ANALYSIS.md#gap-051)|M|[Q14](../planning/MVP_OPEN_QUESTIONS.md#q14)|Контекст срезов|—|—|
|[WF03](../audit/REQUIREMENTS_TRACEABILITY.md#wf03)|Рек.|[GAP-001](../audit/GAP_ANALYSIS.md#gap-001)|M|[Q01](../planning/MVP_OPEN_QUESTIONS.md#q01)|Показ связей [D15](DOMAIN_MODEL.md#d15) [I27](DOMAIN_INVARIANTS.md#i27) [G1](DOMAIN_VALIDATION.md#g1) [G9](DOMAIN_VALIDATION.md#g9)|AC01, AC02|VS1, VS5|
|[WF04](../audit/REQUIREMENTS_TRACEABILITY.md#wf04)|Вопр.|[GAP-051](../audit/GAP_ANALYSIS.md#gap-051)|M|[Q14](../planning/MVP_OPEN_QUESTIONS.md#q14)|Проверка средств|—|—|
|[WF05](../audit/REQUIREMENTS_TRACEABILITY.md#wf05)|Рек.|[GAP-051](../audit/GAP_ANALYSIS.md#gap-051)|W|[Q14](../planning/MVP_OPEN_QUESTIONS.md#q14)|—|—|—|
|[WF06](../audit/REQUIREMENTS_TRACEABILITY.md#wf06)|Рек.|[GAP-004](../audit/GAP_ANALYSIS.md#gap-004)|W|[Q10](../planning/MVP_OPEN_QUESTIONS.md#q10)|—|—|—|
|[WF07](../audit/REQUIREMENTS_TRACEABILITY.md#wf07)|Согл.|[GAP-051](../audit/GAP_ANALYSIS.md#gap-051), [GAP-052](../audit/GAP_ANALYSIS.md#gap-052)|M|[Q14](../planning/MVP_OPEN_QUESTIONS.md#q14)|Предпосылки реализации|—|—|
|[WF08](../audit/REQUIREMENTS_TRACEABILITY.md#wf08)|Выв.|[GAP-052](../audit/GAP_ANALYSIS.md#gap-052)|M|[Q05](../planning/MVP_OPEN_QUESTIONS.md#q05)|Сравнение пути [D08](DOMAIN_MODEL.md#d08) [D16](DOMAIN_MODEL.md#d16) [I14](DOMAIN_INVARIANTS.md#i14) [I24](DOMAIN_INVARIANTS.md#i24) [I31](DOMAIN_INVARIANTS.md#i31) [G1](DOMAIN_VALIDATION.md#g1) [G2](DOMAIN_VALIDATION.md#g2) [G8](DOMAIN_VALIDATION.md#g8)|AC09, AC12|VS1, VS3, VS5|

<a id="ac"></a>
## Критерии и сценарии

Здесь сохранены связи [§13 MVP](../planning/MVP_SCOPE.md#acceptance). Правый столбец указывает предмет будущей сверки. Все критерии целиком относятся к VS5. Реализация и результаты опытов не заявлены.

|Критерий|Сценарии|Предметное основание или отдельное свидетельство|
|---|---|---|
|[AC01](../planning/MVP_SCOPE.md#ac01)|[G6](../planning/MVP_GAMEPLAY_SCENARIOS.md#g6), [G9](../planning/MVP_GAMEPLAY_SCENARIOS.md#g9)|[D14](DOMAIN_MODEL.md#d14) [D15](DOMAIN_MODEL.md#d15) [I03](DOMAIN_INVARIANTS.md#i03) [I27](DOMAIN_INVARIANTS.md#i27) · первый год и три исхода|
|[AC02](../planning/MVP_SCOPE.md#ac02)|[G1](../planning/MVP_GAMEPLAY_SCENARIOS.md#g1)–[G3](../planning/MVP_GAMEPLAY_SCENARIOS.md#g3), [G9](../planning/MVP_GAMEPLAY_SCENARIOS.md#g9)|[D08](DOMAIN_MODEL.md#d08) [I20](DOMAIN_INVARIANTS.md#i20) [I24](DOMAIN_INVARIANTS.md#i24) · две строгие пары N04 с доходом артели|
|[AC03](../planning/MVP_SCOPE.md#ac03)|[G5](../planning/MVP_GAMEPLAY_SCENARIOS.md#g5)|[D03](DOMAIN_MODEL.md#d03) [D04](DOMAIN_MODEL.md#d04) [D11](DOMAIN_MODEL.md#d11) [I08](DOMAIN_INVARIANTS.md#i08) [I09](DOMAIN_INVARIANTS.md#i09) [I11](DOMAIN_INVARIANTS.md#i11) [I13](DOMAIN_INVARIANTS.md#i13) · посев и потери|
|[AC04](../planning/MVP_SCOPE.md#ac04)|[G1](../planning/MVP_GAMEPLAY_SCENARIOS.md#g1), [G2](../planning/MVP_GAMEPLAY_SCENARIOS.md#g2), [G3](../planning/MVP_GAMEPLAY_SCENARIOS.md#g3), [G4](../planning/MVP_GAMEPLAY_SCENARIOS.md#g4), [G5](../planning/MVP_GAMEPLAY_SCENARIOS.md#g5)|[D06](DOMAIN_MODEL.md#d06) [D07](DOMAIN_MODEL.md#d07) [D10](DOMAIN_MODEL.md#d10) [I16](DOMAIN_INVARIANTS.md#i16) [I18](DOMAIN_INVARIANTS.md#i18) [I19](DOMAIN_INVARIANTS.md#i19) [I23](DOMAIN_INVARIANTS.md#i23) · путь и разные цены|
|[AC05](../planning/MVP_SCOPE.md#ac05)|[G1](../planning/MVP_GAMEPLAY_SCENARIOS.md#g1), [G2](../planning/MVP_GAMEPLAY_SCENARIOS.md#g2), [G3](../planning/MVP_GAMEPLAY_SCENARIOS.md#g3), [G4](../planning/MVP_GAMEPLAY_SCENARIOS.md#g4)|[D09](DOMAIN_MODEL.md#d09) [D12](DOMAIN_MODEL.md#d12) [I05](DOMAIN_INVARIANTS.md#i05) [I15](DOMAIN_INVARIANTS.md#i15) [I21](DOMAIN_INVARIANTS.md#i21) [I22](DOMAIN_INVARIANTS.md#i22) · продавец и казна|
|[AC06](../planning/MVP_SCOPE.md#ac06)|[G4](../planning/MVP_GAMEPLAY_SCENARIOS.md#g4), [G6](../planning/MVP_GAMEPLAY_SCENARIOS.md#g6)|[D12](DOMAIN_MODEL.md#d12) [D13](DOMAIN_MODEL.md#d13) [D14](DOMAIN_MODEL.md#d14) [I25](DOMAIN_INVARIANTS.md#i25) [I26](DOMAIN_INVARIANTS.md#i26) · причина, срок, переход|
|[AC07](../planning/MVP_SCOPE.md#ac07)|[G4](../planning/MVP_GAMEPLAY_SCENARIOS.md#g4), [G7](../planning/MVP_GAMEPLAY_SCENARIOS.md#g7)|[I04](DOMAIN_INVARIANTS.md#i04) [I29](DOMAIN_INVARIANTS.md#i29) · выбор до исполнения и отсутствие утечек|
|[AC08](../planning/MVP_SCOPE.md#ac08)|[G1](../planning/MVP_GAMEPLAY_SCENARIOS.md#g1)–[G8](../planning/MVP_GAMEPLAY_SCENARIOS.md#g8)|[I01](DOMAIN_INVARIANTS.md#i01) [I02](DOMAIN_INVARIANTS.md#i02) [I06](DOMAIN_INVARIANTS.md#i06) [I07](DOMAIN_INVARIANTS.md#i07) [I09](DOMAIN_INVARIANTS.md#i09) [I12](DOMAIN_INVARIANTS.md#i12) [I14](DOMAIN_INVARIANTS.md#i14) [I17](DOMAIN_INVARIANTS.md#i17) [I30](DOMAIN_INVARIANTS.md#i30) · сверки сторон и года|
|[AC09](../planning/MVP_SCOPE.md#ac09)|[G8](../planning/MVP_GAMEPLAY_SCENARIOS.md#g8)|[I03](DOMAIN_INVARIANTS.md#i03) [I31](DOMAIN_INVARIANTS.md#i31) · до и после фиксации|
|[AC10](../planning/MVP_SCOPE.md#ac10)|[G2](../planning/MVP_GAMEPLAY_SCENARIOS.md#g2), [G4](../planning/MVP_GAMEPLAY_SCENARIOS.md#g4), [G6](../planning/MVP_GAMEPLAY_SCENARIOS.md#g6), [G8](../planning/MVP_GAMEPLAY_SCENARIOS.md#g8)|[I28](DOMAIN_INVARIANTS.md#i28) · совпадение сроков и циклы|
|[AC11](../planning/MVP_SCOPE.md#ac11)|[G3](../planning/MVP_GAMEPLAY_SCENARIOS.md#g3), [G4](../planning/MVP_GAMEPLAY_SCENARIOS.md#g4), [G6](../planning/MVP_GAMEPLAY_SCENARIOS.md#g6), [G7](../planning/MVP_GAMEPLAY_SCENARIOS.md#g7), [G8](../planning/MVP_GAMEPLAY_SCENARIOS.md#g8), [G9](../planning/MVP_GAMEPLAY_SCENARIOS.md#g9)|[D16](DOMAIN_MODEL.md#d16) [I19](DOMAIN_INVARIANTS.md#i19) [I32](DOMAIN_INVARIANTS.md#i32) · повтор, первая разница|
|[AC12](../planning/MVP_SCOPE.md#ac12)|[G2](../planning/MVP_GAMEPLAY_SCENARIOS.md#g2), [G4](../planning/MVP_GAMEPLAY_SCENARIOS.md#g4), [G6](../planning/MVP_GAMEPLAY_SCENARIOS.md#g6), [G8](../planning/MVP_GAMEPLAY_SCENARIOS.md#g8)|[D01](DOMAIN_MODEL.md#d01) [D16](DOMAIN_MODEL.md#d16) [I02](DOMAIN_INVARIANTS.md#i02) [I28](DOMAIN_INVARIANTS.md#i28) [I32](DOMAIN_INVARIANTS.md#i32) · версии и продолжения|
|[AC13](../planning/MVP_SCOPE.md#ac13)|[G1](../planning/MVP_GAMEPLAY_SCENARIOS.md#g1), [G7](../planning/MVP_GAMEPLAY_SCENARIOS.md#g7)–[G9](../planning/MVP_GAMEPLAY_SCENARIOS.md#g9)|[I03](DOMAIN_INVARIANTS.md#i03) [I29](DOMAIN_INVARIANTS.md#i29) [I32](DOMAIN_INVARIANTS.md#i32) · локальный путь и ввод, нужна проверка среды|
|[AC14](../planning/MVP_SCOPE.md#ac14)|[G3](../planning/MVP_GAMEPLAY_SCENARIOS.md#g3), [G7](../planning/MVP_GAMEPLAY_SCENARIOS.md#g7), [G8](../planning/MVP_GAMEPLAY_SCENARIOS.md#g8)|[I01](DOMAIN_INVARIANTS.md#i01) [I09](DOMAIN_INVARIANTS.md#i09) [I32](DOMAIN_INVARIANTS.md#i32) · разбор VS2 и изменение данных пути|
|[AC15](../planning/MVP_SCOPE.md#ac15)|[G1](../planning/MVP_GAMEPLAY_SCENARIOS.md#g1)–[G9](../planning/MVP_GAMEPLAY_SCENARIOS.md#g9)|[I29](DOMAIN_INVARIANTS.md#i29) [I31](DOMAIN_INVARIANTS.md#i31) [I32](DOMAIN_INVARIANTS.md#i32) · единый конечный автоматический запуск без пропусков|
|[AC16](../planning/MVP_SCOPE.md#ac16)|[G9](../planning/MVP_GAMEPLAY_SCENARIOS.md#g9)|[I12](DOMAIN_INVARIANTS.md#i12) [I27](DOMAIN_INVARIANTS.md#i27) [I28](DOMAIN_INVARIANTS.md#i28) · серия и отдельные 200 лет|
|[AC17](../planning/MVP_SCOPE.md#ac17)|[G9](../planning/MVP_GAMEPLAY_SCENARIOS.md#g9)|[I32](DOMAIN_INVARIANTS.md#i32) · измерения H1 и решение по превышениям|
|[AC18](../planning/MVP_SCOPE.md#ac18)|[G9](../planning/MVP_GAMEPLAY_SCENARIOS.md#g9)|[D10](DOMAIN_MODEL.md#d10) [D11](DOMAIN_MODEL.md#d11) [I29](DOMAIN_INVARIANTS.md#i29) · игроки H2, пары и оборот H3|

## Проверка применения поправок

|Решение|Где проверить в модели|Различающий случай|
|---|---|---|
|R01 П2 N01|[D06](DOMAIN_MODEL.md#d06) [D07](DOMAIN_MODEL.md#d07) [I15](DOMAIN_INVARIANTS.md#i15) [I16](DOMAIN_INVARIANTS.md#i16) [I19](DOMAIN_INVARIANTS.md#i19) [G3](DOMAIN_VALIDATION.md#g3) [G5](DOMAIN_VALIDATION.md#g5)|Границы D/E, потеря места, 6 из 10 при неурожае в обоих порядках. VS2–VS3, AC04, AC05, AC08|
|R02 П2 N02|[D10](DOMAIN_MODEL.md#d10) [I23](DOMAIN_INVARIANTS.md#i23) [G1](DOMAIN_VALIDATION.md#g1) [G3](DOMAIN_VALIDATION.md#g3) [G9](DOMAIN_VALIDATION.md#g9)|Равенство 4/4 и остановка оборота|
|R03 П2 [N04](../planning/MVP_OPEN_QUESTIONS.md#n04)|[D08](DOMAIN_MODEL.md#d08) [I24](DOMAIN_INVARIANTS.md#i24) [G1](DOMAIN_VALIDATION.md#g1) [G2](DOMAIN_VALIDATION.md#g2) [G9](DOMAIN_VALIDATION.md#g9)|Оплата до D позволяет артели купить самой, при нужде за рекой эффект иной. В G9 учитывать доход и сокращение заготовки в обеих парах N04. VS3, VS5, AC02, AC05, AC18|
|R04 П3 N03|[D13](DOMAIN_MODEL.md#d13) [I25](DOMAIN_INVARIANTS.md#i25) [G4](DOMAIN_VALIDATION.md#g4) [G6](DOMAIN_VALIDATION.md#g6) [G8](DOMAIN_VALIDATION.md#g8)|Одна льгота, разные ответы|
|R05 П1 П2 N04|[D16](DOMAIN_MODEL.md#d16) [I29](DOMAIN_INVARIANTS.md#i29) [I32](DOMAIN_INVARIANTS.md#i32) [G7](DOMAIN_VALIDATION.md#g7) [G9](DOMAIN_VALIDATION.md#g9)|Скрытый факт, видимая сводка, два ряда воздействий|
|R06 П1 П3 N05|[D15](DOMAIN_MODEL.md#d15) [I27](DOMAIN_INVARIANTS.md#i27) [G5](DOMAIN_VALIDATION.md#g5) [G6](DOMAIN_VALIDATION.md#g6) [G9](DOMAIN_VALIDATION.md#g9)|Исчезновение в 17 и 18|
|R07 П2 N06|[D05](DOMAIN_MODEL.md#d05) [D11](DOMAIN_MODEL.md#d11) [I12](DOMAIN_INVARIANTS.md#i12) [I13](DOMAIN_INVARIANTS.md#i13) [G5](DOMAIN_VALIDATION.md#g5) [G9](DOMAIN_VALIDATION.md#g9)|Последнее семя и полное исчерпание|
|R08 П1 N07|[D16](DOMAIN_MODEL.md#d16) [I03](DOMAIN_INVARIANTS.md#i03) [I31](DOMAIN_INVARIANTS.md#i31) [I32](DOMAIN_INVARIANTS.md#i32) [G8](DOMAIN_VALIDATION.md#g8) [G9](DOMAIN_VALIDATION.md#g9)|Старая команда и новое продолжение|
|R09 П1–П3|[I32](DOMAIN_INVARIANTS.md#i32) [G9](DOMAIN_VALIDATION.md#g9)|Раздельные свидетельства AC15–AC18|
|R10 П1 П3|[D12](DOMAIN_MODEL.md#d12) [I01](DOMAIN_INVARIANTS.md#i01) [I22](DOMAIN_INVARIANTS.md#i22) [G1](DOMAIN_VALIDATION.md#g1) [G4](DOMAIN_VALIDATION.md#g4) [G6](DOMAIN_VALIDATION.md#g6) [G7](DOMAIN_VALIDATION.md#g7) [G8](DOMAIN_VALIDATION.md#g8)|DR31, AR05/NF06 и отдельное сравнение WF08|

[Пределы закрытия AC и WF](DOMAIN_DESIGN_REPORT.md#evidence) · [Что остаётся за пределами модели](DOMAIN_MODEL.md#future)
