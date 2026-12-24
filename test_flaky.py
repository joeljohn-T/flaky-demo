import pytest
import random


def test_stable_math():
    assert 1 + 1 == 2


def test_stable_string():
    assert "abc".upper() == "ABC"


def test_flaky_30_percent():
    assert random.random() > 0.30


@pytest.mark.skip(reason='quarantined by flaky-test-hunter: failed 2/24 runs, passed and failed on the same commit 1x')
def test_flaky_10_percent():
    assert random.random() > 0.10
