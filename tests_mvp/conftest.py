"""Для полной команды сверяем опись до запуска и все три фазы после."""

import os
from collections import Counter
from pathlib import Path

import pytest

EXPECTED = [
    "tests_mvp/test_container.py::test_no_reentry",
    "tests_mvp/test_container.py::test_lost_lock_without_competitor",
    "tests_mvp/test_container.py::test_refuse_mutation",
    "tests_mvp/test_container.py::test_recovery_failure",
    "tests_mvp/test_container.py::test_build_and_binding",
    "tests_mvp/test_container.py::test_gate",
    "tests_mvp/test_container.py::test_constraints",
    "tests_mvp/test_container.py::test_wrong_file",
    "tests_mvp/test_container.py::test_lock_loss",
    "tests_mvp/test_container.py::test_replacement",
    "tests_mvp/test_container.py::test_modes_and_damage",
    "tests_mvp/test_container.py::test_external_bounds",
    "tests_mvp/test_container.py::test_only_next_version",
    "tests_mvp/test_container.py::test_unlock_during_append",
    "tests_mvp/test_container.py::test_revocation_on_exit",
    *[
        f"tests_mvp/test_container.py::test_coordination[{case}]"
        for case in ("missing", "corrupt", "instance", "generation")
    ],
    "tests_mvp/test_format.py::test_bytes",
    *[
        f"tests_mvp/test_format.py::test_invalid_ratio[{case}]"
        for case in ("zero", "gcd", "division", "sign", "length", "digits")
    ],
    *[
        f"tests_mvp/test_format.py::test_invalid_fraction[{case}]"
        for case in ("gcd", "zero", "sign", "division", "bool-a", "bool-b")
    ],
    "tests_mvp/test_format.py::test_limits",
    "tests_mvp/test_format.py::test_boundaries",
    "tests_mvp/test_format.py::test_before_projection",
    "tests_mvp/test_format.py::test_receipt_and_report",
    "tests_mvp/test_format.py::test_supply",
    "tests_mvp/test_format.py::test_modes",
    "tests_mvp/test_year.py::test_year_table[0-0-0-0-12-4-4]",
    "tests_mvp/test_year.py::test_year_table[5-1-3-2-9-3-3]",
    "tests_mvp/test_year.py::test_year_table[6-2-6-0-6-2-2]",
    "tests_mvp/test_year.py::test_year_table[12-4-12-0-0-0-0]",
    "tests_mvp/test_year.py::test_next_choice",
    "tests_mvp/test_year.py::test_next_finance_source[check_draft]",
    "tests_mvp/test_year.py::test_next_finance_source[confirm]",
    "tests_mvp/test_year.py::test_next_finance_source[prepare]",
    "tests_mvp/test_year.py::test_next_finance_evidence",
    "tests_mvp/test_year.py::test_old_limit_at_next_choice",
    "tests_mvp/test_year.py::test_wrong_start",
    "tests_mvp/test_year.py::test_missing_or_changed_flows",
    "tests_mvp/test_year.py::test_owner_boundaries",
    "tests_mvp/test_year.py::test_discard_year[continue_g1]",
    "tests_mvp/test_year.py::test_discard_year[summarize]",
    "tests_mvp/test_year.py::test_discard_year[next_opening]",
    "tests_mvp/test_year.py::test_discard_year[deliver]",
    "tests_mvp/test_year.py::test_discard_year[finish]",
    "tests_mvp/test_year.py::test_discard_year[close_year]",
    "tests_mvp/test_year.py::test_incomplete_year",
    "tests_mvp/test_year.py::test_decision_substitution[5-4]",
    "tests_mvp/test_year.py::test_decision_substitution[5-3]",
    "tests_mvp/test_year.py::test_decision_substitution[0-2]",
    "tests_mvp/test_year.py::test_decision_substitution[6-8]",
    "tests_mvp/test_year.py::test_decision_fields",
    "tests_mvp/test_year.py::test_food_dates",
    "tests_mvp/test_year.py::test_calendar_types",
    "tests_mvp/test_year.py::test_start_counters",
    "tests_mvp/test_scheduler.py::test_calls_and_reads[0-0]",
    "tests_mvp/test_scheduler.py::test_calls_and_reads[5-1]",
    "tests_mvp/test_scheduler.py::test_calls_and_reads[6-2]",
    "tests_mvp/test_scheduler.py::test_calls_and_reads[12-4]",
    "tests_mvp/test_scheduler.py::test_future_finance[5-5]",
    "tests_mvp/test_scheduler.py::test_future_finance[5-10]",
    "tests_mvp/test_scheduler.py::test_future_finance[0-5]",
    "tests_mvp/test_scheduler.py::test_future_finance[0-10]",
    "tests_mvp/test_scheduler.py::test_future_price",
    "tests_mvp/test_scheduler.py::test_wrong_dependencies",
    "tests_mvp/test_scheduler.py::test_order_fault[omit]",
    "tests_mvp/test_scheduler.py::test_order_fault[repeat]",
    "tests_mvp/test_scheduler.py::test_order_fault[swap]",
    "tests_mvp/test_scheduler.py::test_order_fault[unfinished]",
    "tests_mvp/test_consumption.py::test_consumption_table[0-0-0-0-4]",
    "tests_mvp/test_consumption.py::test_consumption_table[5-1-3-1-3]",
    "tests_mvp/test_consumption.py::test_consumption_table[6-2-6-2-2]",
    "tests_mvp/test_consumption.py::test_consumption_table[12-4-12-4-0]",
    "tests_mvp/test_consumption.py::test_read_food_twice",
    "tests_mvp/test_consumption.py::test_wrong_food_basis",
    "tests_mvp/test_consumption.py::test_incomplete_consumption",
    "tests_mvp/test_consumption.py::test_discard_food[consume]",
    "tests_mvp/test_consumption.py::test_discard_food[measure]",
    "tests_mvp/test_consumption.py::test_discard_food[record]",
    "tests_mvp/test_aid.py::test_owner_order",
    "tests_mvp/test_aid.py::test_aid_table[0-0-0-12-0-4]",
    "tests_mvp/test_aid.py::test_aid_table[5-1-3-9-2-3]",
    "tests_mvp/test_aid.py::test_aid_table[6-2-6-6-0-2]",
    "tests_mvp/test_aid.py::test_aid_table[12-4-12-0-0-0]",
    "tests_mvp/test_aid.py::test_small_market",
    "tests_mvp/test_aid.py::test_wrong_basis",
    "tests_mvp/test_aid.py::test_wrong_payee",
    "tests_mvp/test_aid.py::test_incomplete_exchange",
    "tests_mvp/test_aid.py::test_discard_aid[reserve]",
    "tests_mvp/test_aid.py::test_discard_aid[sell]",
    "tests_mvp/test_aid.py::test_discard_aid[pay]",
    "tests_mvp/test_aid.py::test_discard_aid[deliver]",
    "tests_mvp/test_aid.py::test_discard_aid[release]",
    "tests_mvp/test_aid.py::test_discard_aid[close]",
    "tests_mvp/test_grain.py::test_unsold_and_protected",
    "tests_mvp/test_grain.py::test_four_transfers",
    "tests_mvp/test_grain.py::test_wrong_grain",
    "tests_mvp/test_finance.py::test_reserve_pay_release",
    "tests_mvp/test_finance.py::test_request_quantity",
    "tests_mvp/test_finance.py::test_payment_boundaries",
    "tests_mvp/test_finance.py::test_wrong_payment",
    "tests_mvp/test_finance.py::test_wrong_reserve",
    "tests_mvp/test_candidate.py::test_private_decision",
    "tests_mvp/test_candidate.py::test_rejected_before_registration",
    "tests_mvp/test_candidate.py::test_order_and_reads",
    "tests_mvp/test_candidate.py::test_discard[register]",
    "tests_mvp/test_candidate.py::test_discard[bind]",
    "tests_mvp/test_candidate.py::test_discard[authorize]",
    "tests_mvp/test_candidate.py::test_corrupt_candidate",
    "tests_mvp/test_candidate.py::test_decision_prefix",
    "tests_mvp/test_admission.py::test_wrong_budget_approval",
    "tests_mvp/test_admission.py::test_correction_and_cancel",
    "tests_mvp/test_admission.py::test_budget_boundaries",
    "tests_mvp/test_admission.py::test_invalid_content",
    "tests_mvp/test_admission.py::test_full_plan_is_checked",
    "tests_mvp/test_admission.py::test_right_before_details",
    "tests_mvp/test_admission.py::test_private_accounts",
    "tests_mvp/test_opening.py::test_first_opening",
    "tests_mvp/test_opening.py::test_g1_owners",
    "tests_mvp/test_opening.py::test_read_isolated",
    "tests_mvp/test_opening.py::test_calendar_independent",
    "tests_mvp/test_identity.py::test_root_and_keys",
    "tests_mvp/test_identity.py::test_foreign_opening[campaign]",
    "tests_mvp/test_identity.py::test_foreign_opening[generation]",
    "tests_mvp/test_identity.py::test_foreign_opening[branch]",
    "tests_mvp/test_identity.py::test_foreign_opening[version]",
    "tests_mvp/test_identity.py::test_foreign_opening[origin]",
    "tests_mvp/test_identity.py::test_wrong_expected_version",
    "tests_mvp/test_identity.py::test_participant_kinds",
    "tests_mvp/test_identity.py::test_reference_scope",
    "tests_mvp/test_identity.py::test_wrong_id_type",
    "tests_mvp/test_identity.py::test_invalid_values",
    "tests_mvp/test_processes.py::test_interrupted_launch[before]",
    "tests_mvp/test_processes.py::test_interrupted_launch[after]",
    "tests_mvp/test_processes.py::test_interrupted_launch[deep]",
    "tests_mvp/test_processes.py::test_interrupted_launch[running]",
    "tests_mvp/test_processes.py::test_no_late_write[nested]",
    "tests_mvp/test_processes.py::test_no_late_write[error]",
    "tests_mvp/test_processes.py::test_no_late_write[step]",
    "tests_mvp/test_processes.py::test_no_late_write[total]",
    "tests_mvp/test_imports.py::test_clean_import",
    "tests_mvp/test_imports.py::test_child_sum",
    "tests_mvp/test_quantities.py::test_cost",
    "tests_mvp/test_quantities.py::test_units",
    "tests_mvp/test_quantities.py::test_balance[coins]",
    "tests_mvp/test_quantities.py::test_balance[measures]",
    "tests_mvp/test_quantities.py::test_non_integer[bool]",
    "tests_mvp/test_quantities.py::test_non_integer[float]",
    "tests_mvp/test_quantities.py::test_non_integer[text]",
    "tests_mvp/test_quantities.py::test_negative",
]
RESULT = os.environ.get("MVP_RESULT")
reports: list[tuple[str, str, bool]] = []


def pytest_collection_finish(session: pytest.Session) -> None:
    if RESULT and session.items:
        actual = Counter(item.nodeid for item in session.items)
        required = Counter(EXPECTED)
        if actual != required:
            pytest.exit(f"Нет {required - actual}, лишние {actual - required}", returncode=6)


def pytest_runtest_logreport(report: pytest.TestReport) -> None:
    passed = report.passed and not hasattr(report, "wasxfail")
    reports.append((report.nodeid, report.when, passed))


def pytest_sessionfinish(session: pytest.Session, exitstatus: int) -> None:
    if RESULT and exitstatus == 0:
        expected = Counter(
            (key, phase, True)
            for key in EXPECTED
            for phase in ("setup", "call", "teardown")
        )
        if EXPECTED and Counter(reports) == expected:
            Path(RESULT).touch()
