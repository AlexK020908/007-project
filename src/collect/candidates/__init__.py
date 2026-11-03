"""Candidate column sets tested after the main study (docs/experiments.md, "Candidate features").

Each module builds one set as data/final/<wallet>_<set>.csv, keyed by decision_id and coin, from
information available at the row's moment only; `python -m study.feature_test --set <set>` then tests it.
"""
