"""Для полной команды сверяем опись до запуска и все три фазы после."""

import os
from collections import Counter
from pathlib import Path

import pytest

EXPECTED = [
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
