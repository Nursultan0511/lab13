from hypothesis import given, strategies as st
import pytest

import calc


@given(score=st.integers(min_value=0, max_value=100))
def test_letter_grade_is_in_documented_output_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(low=st.integers(0, 100), high=st.integers(0, 100))
def test_letter_grade_is_monotone(low, high):
    if low <= high:
        rank = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}
        assert rank[calc.letter_grade(low)] <= rank[calc.letter_grade(high)]


@given(scores=st.lists(st.integers(0, 100), min_size=1, max_size=30))
def test_gpa_stays_in_documented_range(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(scores=st.lists(st.integers(0, 100), min_size=1, max_size=30))
def test_gpa_is_invariant_under_reordering(scores):
    assert calc.gpa(scores) == pytest.approx(calc.gpa(list(reversed(scores))))


@given(gpa_val=st.floats(0, 4, allow_nan=False), credits=st.integers(0, 30))
def test_violation_always_blocks_scholarship(gpa_val, credits):
    assert calc.scholarship(gpa_val, credits, True) == 0


@given(low=st.floats(0, 4, allow_nan=False), credits=st.integers(0, 30))
def test_scholarship_is_monotone_in_gpa(low, credits):
    high = min(4.0, low + 0.2)
    assert calc.scholarship(low, credits, False) <= calc.scholarship(
        high, credits, False
    )


@given(gpa_val=st.one_of(st.integers(-5, -1), st.integers(5, 10)))
def test_scholarship_rejects_gpa_outside_documented_range(gpa_val):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, 0, False)


@given(lab=st.integers(min_value=-5, max_value=60))
def test_total_score_rejects_lab_outside_documented_range(lab):
    # The specification allows lab scores only from 0 through 40.
    if not 0 <= lab <= 40:
        with pytest.raises(ValueError):
            calc.total_score(0, lab, 0, 0, 0)
    else:
        total = calc.total_score(0, lab, 0, 0, 0)
        assert 0 <= total <= 100
