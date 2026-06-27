"""Core transaction helpers for the budget CLI app."""

from __future__ import annotations

import csv
from pathlib import Path
from typing import TypedDict


class Transaction(TypedDict):
    """A single budget transaction."""

    date: str
    type: str
    category: str
    description: str
    amount: int
    memo: str


class MonthSummary(TypedDict):
    """Aggregated values for one month."""

    income: int
    expense: int
    net: int


def add_transaction(
    transactions: list[Transaction],
    date: str,
    type: str,
    category: str,
    description: str,
    amount: int,
    memo: str = "",
) -> list[Transaction]:
    """Return a new transaction list with one transaction appended."""
    transaction = Transaction(
        date=date,
        type=type,
        category=category,
        description=description,
        amount=amount,
        memo=memo,
    )
    return [*transactions, transaction]


def get_balance(transactions: list[Transaction]) -> float:
    """Return the sum of all transaction amounts."""
    return float(sum(transaction["amount"] for transaction in transactions))


def filter_by_category(
    transactions: list[Transaction],
    category: str,
) -> list[Transaction]:
    """Return transactions matching a category, ignoring case."""
    target = category.casefold()
    return [
        Transaction(**transaction)
        for transaction in transactions
        if transaction["category"].casefold() == target
    ]


def load_transactions_from_csv(path: str | Path) -> list[Transaction]:
    """Load transactions from a utf-8-sig CSV file."""
    csv_path = Path(path)
    with csv_path.open("r", encoding="utf-8-sig", newline="") as csv_file:
        return [_row_to_transaction(row) for row in csv.DictReader(csv_file)]


def monthly_summary(
    transactions: list[Transaction],
) -> dict[str, MonthSummary]:
    """Return monthly income, expense, and net totals."""
    summaries: dict[str, MonthSummary] = {}
    for transaction in transactions:
        month = transaction["date"][:7]
        summary = summaries.setdefault(month, _empty_summary())
        _apply_transaction(summary, transaction["amount"])
    return summaries


def _row_to_transaction(row: dict[str, str]) -> Transaction:
    return Transaction(
        date=row["date"],
        type=row["type"],
        category=row["category"],
        description=row["description"],
        amount=int(row["amount"]),
        memo=row["memo"],
    )


def _empty_summary() -> MonthSummary:
    return MonthSummary(income=0, expense=0, net=0)


def _apply_transaction(summary: MonthSummary, amount: int) -> None:
    if amount >= 0:
        summary["income"] += amount
    else:
        summary["expense"] += amount
    summary["net"] += amount
