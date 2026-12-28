# Quality checks

`src/run_tests.py` (everything), `check_structure.py`, `check_contribution.py`, `check_c_syntax.py`.

## Testing

`tests/test_checks.py` runs the two checkers against temporary repositories.

## Limitations

`run_tests.py` and `check_c_syntax.py` have no tests. The contribution check verifies that a record and tests changed, not that they are good.
