# Score utility
Python 3.10+; standard library only. Run from project root.
Run: python app.py
Existing checks: python checks.py
Regression: python regression_check.py (complete expected-value skeleton first)
Record:
actual problem:The new entries total were adding the previous entry's total too
cause: the total=0 was outside the outer loop
fix:moved the outer total=0 into outer for loop above inner for loop,
commands:python app.py , pyython checks.py , python regression_check.py
one testing limit:non-integer and negative numbers not tested.

