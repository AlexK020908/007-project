"""Tests for the collector and the study. They use small made-up data only: no Dune, no node, no
Claude, no files outside a temporary folder.

    .venv\\Scripts\\python -m pytest tests
"""
import os
import sys
import tomllib

import pytest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "src"))


@pytest.fixture
def cfg():
    """The real experiments/config.toml, so a test sees the settings the collector runs with."""
    with open(os.path.join(ROOT, "experiments", "config.toml"), "rb") as f:
        return tomllib.load(f)
