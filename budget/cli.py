"""Command line interface for CSV budget summaries."""

from __future__ import annotations

import argparse
from pathlib import Path

from budget.core import get_balance, load_transactions_from_csv, monthly_summary


def build_parser() -> argparse.ArgumentParser:
    """Build the CLI argument parser."""
    parser = argparse.ArgumentParser(description="Analyze budget CSV files.")
    parser.add_argument("csv_file", type=Path, help="Path to a transaction CSV file.")
    parser.add_argument(
        "--monthly",
        action="store_true",
        help="Print monthly income, expense, and net totals.",
    )
    return parser


def main() -> None:
    """Run the budget CLI."""
    args = build_parser().parse_args()
    transactions = load_transactions_from_csv(args.csv_file)

    if args.monthly:
        for month, summary in sorted(monthly_summary(transactions).items()):
            print(
                f"{month}: income={summary['income']} "
                f"expense={summary['expense']} net={summary['net']}"
            )
        return

    print(f"balance={get_balance(transactions):.0f}")


if __name__ == "__main__":
    main()
