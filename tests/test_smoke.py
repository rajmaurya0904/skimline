"""Smoke test: package imports cleanly. Replace/extend as modules land."""

import skimline


def test_version_is_set() -> None:
    assert skimline.__version__
