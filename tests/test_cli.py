from pathlib import Path

from budget import cli


DATA_DIR = Path(__file__).resolve().parents[1] / "data"


def test_cli_prints_balance(monkeypatch, capsys) -> None:
    csv_file = DATA_DIR / "step2_transactions.csv"
    monkeypatch.setattr("sys.argv", ["budget", str(csv_file)])

    cli.main()

    assert capsys.readouterr().out == "balance=3341700\n"


def test_cli_prints_monthly_summary(monkeypatch, capsys) -> None:
    csv_file = DATA_DIR / "step3_transactions.csv"
    monkeypatch.setattr("sys.argv", ["budget", str(csv_file), "--monthly"])

    cli.main()

    assert capsys.readouterr().out == (
        "2026-01: income=3500000 expense=-158300 net=3341700\n"
        "2026-02: income=3600000 expense=-210000 net=3390000\n"
    )
