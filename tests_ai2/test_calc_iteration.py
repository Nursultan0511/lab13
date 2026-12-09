"""Follow-up cases added after reviewing the first coverage report."""

import pytest

import calc


@pytest.mark.parametrize(
    "parts",
    [(-1, 0, 0, 0, 0), (0, -1, 0, 0, 0), (0, 0, -1, 0, 0), (0, 0, 0, 0, -1)],
)
def test_total_score_rejects_negative_components(parts):
    with pytest.raises(ValueError):
        calc.total_score(*parts)
