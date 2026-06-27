from pathlib import Path

import pytest

from budget.core import (
    Transaction,
    add_transaction,
    filter_by_category,
    get_balance,
    load_transactions_from_csv,
    monthly_summary,
)


DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def test_add_transaction_increases_length() -> None:
    transactions: list[Transaction] = []

    result = add_transaction(
        transactions,
        "2026-01-01",
        "expense",
        "Food",
        "Lunch",
        -12000,
        "weekday",
    )

    assert len(result) == 1
    assert transactions == []


def test_add_transaction_stores_negative_expense_amount() -> None:
    result = add_transaction([], "2026-01-02", "expense", "Food", "Coffee", -4500)

    assert result[0]["amount"] == -4500
    assert result[0]["type"] == "expense"


def test_add_transaction_stores_positive_income_amount() -> None:
    result = add_transaction([], "2026-01-03", "income", "Salary", "Pay", 3500000)

    assert result[0]["amount"] == 3500000
    assert result[0]["type"] == "income"


def test_add_transaction_accepts_empty_description() -> None:
    result = add_transaction([], "2026-01-04", "expense", "Etc", "", -1000)

    assert result[0]["description"] == ""


def test_get_balance_sums_income_and_expenses() -> None:
    transactions = load_transactions_from_csv(DATA_DIR / "step2_transactions.csv")

    assert get_balance(transactions) == pytest.approx(3341700.0)


def test_get_balance_returns_zero_for_empty_list() -> None:
    assert get_balance([]) == 0.0


def test_filter_by_category_matches_case_insensitively() -> None:
    transactions = load_transactions_from_csv(DATA_DIR / "step2_transactions.csv")

    result = filter_by_category(transactions, "food")

    assert [transaction["description"] for transaction in result] == [
        "Lunch",
        "Coffee",
    ]


def test_filter_by_category_returns_empty_list_for_missing_category() -> None:
    transactions = load_transactions_from_csv(DATA_DIR / "step2_transactions.csv")

    assert filter_by_category(transactions, "Travel") == []


def test_filter_by_category_returns_independent_copies() -> None:
    transactions = load_transactions_from_csv(DATA_DIR / "step2_transactions.csv")
    result = filter_by_category(transactions, "Food")

    result[0]["description"] = "Changed"

    assert transactions[0]["description"] == "Lunch"


def test_load_transactions_from_csv_converts_amount_to_int() -> None:
    transactions = load_transactions_from_csv(DATA_DIR / "step1_transactions.csv")

    assert transactions[0] == {
        "date": "2026-01-01",
        "type": "expense",
        "category": "Food",
        "description": "Lunch",
        "amount": -12000,
        "memo": "weekday",
    }
    assert isinstance(transactions[0]["amount"], int)


def test_monthly_summary_groups_income_expense_and_net() -> None:
    transactions = load_transactions_from_csv(DATA_DIR / "step3_transactions.csv")

    assert monthly_summary(transactions) == {
        "2026-01": {"income": 3500000, "expense": -158300, "net": 3341700},
        "2026-02": {"income": 3600000, "expense": -210000, "net": 3390000},
    }


def test_large_csv_loads_5000_transactions() -> None:
    transactions = load_transactions_from_csv(DATA_DIR / "step4_large_transactions.csv")

    assert len(transactions) == 5000


def test_large_csv_balance_is_correct() -> None:
    transactions = load_transactions_from_csv(DATA_DIR / "step4_large_transactions.csv")

    assert get_balance(transactions) == pytest.approx(500000.0)


def test_large_csv_monthly_summary_has_at_least_65_months() -> None:
    transactions = load_transactions_from_csv(DATA_DIR / "step4_large_transactions.csv")

    assert len(monthly_summary(transactions)) >= 65
