"""Specification-oriented pytest cases (AI assistant 1 draft)."""

import pytest

import calc


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, 100.01])
def test_letter_grade_rejects_out_of_range_score(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_uses_letter_grade_points():
    # A, B, C, D, F map to 4, 3, 2, 1, 0 respectively.
    assert calc.gpa([90, 80, 70, 60, 59.99]) == pytest.approx(2.0)


def test_gpa_rejects_empty_input():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        (3.8, 15, False, 100),
        (4.0, 15, False, 100),
        (3.4, 12, False, 70),
        (3.8, 14, False, 70),
        (3.4, 11, False, 50),
        (3.0, 0, False, 50),
        (2.99, 30, False, 0),
        (4.0, 30, True, 0),
    ],
)
def test_scholarship_rules(gpa_val, credits, has_violation, expected):
    assert calc.scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(("gpa_val", "credits"), [(-0.01, 15), (4.01, 15), (3, -1)])
def test_scholarship_rejects_invalid_range(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


def test_total_score_zero_and_maximum_valid_scores():
    assert calc.total_score(0, 0, 0, 0, 0) == 0
    assert calc.total_score(10, 40, 10, 10, 30) == 100


@pytest.mark.parametrize(
    "parts",
    [
        (-1, 0, 0, 0, 0),
        (11, 0, 0, 0, 0),
        (0, -1, 0, 0, 0),
        (0, 0, -1, 0, 0),
        (0, 0, 0, 11, 0),
        (0, 0, 0, 0, -1),
        (0, 0, 0, 0, 31),
    ],
)
def test_total_score_rejects_invalid_component(parts):
    with pytest.raises(ValueError):
        calc.total_score(*parts)
