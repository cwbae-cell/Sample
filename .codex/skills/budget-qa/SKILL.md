# Budget QA Skill

Use this skill when reviewing the budget CLI app before commits or releases.

Run:

```powershell
pytest
radon cc budget tests
xenon --max-absolute B --max-modules B --max-average A budget
flake8 budget tests
```

Review:

- Type hints on every public function.
- Function length no more than 50 lines.
- Cyclomatic complexity no more than 10.
- Branch coverage remains 100%.
- CSV parsing uses `utf-8-sig`.
- `amount` values are converted to `int`.
- Large data tests use `data/step4_large_transactions.csv`.

