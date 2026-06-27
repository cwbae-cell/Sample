# Project Guide

## Project

This repository is a Python CLI budget app that stores and analyzes
transactions from CSV files.

## Coding Rules

- Use type hints for all public functions.
- Keep each function to 50 lines or fewer.
- Keep cyclomatic complexity at 10 or lower.
- Prefer small pure functions in `budget/core.py`.

## TDD Rules

- Write or update tests before implementation.
- Keep tests deterministic and independent from the current working directory.

## Quality Rules

- Before committing, run the `qa_engineer` subagent review.
- Required local checks:
  - `pytest`
  - `radon cc budget tests`
  - `xenon --max-absolute B --max-modules B --max-average A budget`
  - `flake8 budget tests`

## Commit Rules

- Commit after each completed feature.
- Push completed work to the configured GitHub remote.

