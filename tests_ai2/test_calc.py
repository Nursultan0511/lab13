"""Assistant 2: independent edge and contract cases for calc."""

import pytest

import calc


@pytest.mark.parametrize("score", [0, 100])
def test_letter_grade_accepts_inclusive_score_endpoints(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@pytest.mark.parametrize("scores", [[100], [90, 100], [60, 70, 80]])
def test_gpa_is_bounded(scores):
    assert 0 <= calc.gpa(scores) <= 4


@pytest.mark.parametrize(
    ("gpa_val", "credits", "expected"),
    [
        (3.8, 15, 100),
        (3.79, 15, 70),
        (3.4, 12, 70),
        (3.39, 12, 50),
        (3.0, 0, 50),
        (2.99, 30, 0),
    ],
)
def test_scholarship_threshold_combinations(gpa_val, credits, expected):
    assert calc.scholarship(gpa_val, credits, False) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits"), [(-0.1, 15), (4.1, 15), (3.0, -1)]
)
def test_scholarship_rejects_out_of_range_inputs(gpa_val, credits):
    with pytest.raises(ValueError):
        calc.scholarship(gpa_val, credits, False)


@pytest.mark.parametrize(
    ("parts", "expected"),
    [((5, 20, 5, 5, 15), 50), ((10, 40, 10, 10, 30), 100)],
)
def test_total_score_sums_valid_specification_inputs(parts, expected):
    assert calc.total_score(*parts) == expected
