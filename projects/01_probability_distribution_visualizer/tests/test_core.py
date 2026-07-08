from __future__ import annotations

import math

import pytest

from probability_visualizer.core import entropy_bits, validate_distribution


def test_validate_distribution_accepts_valid_probabilities() -> None:
    distribution = validate_distribution(["cat", "dog"], [0.6, 0.4])

    assert distribution.tokens == ("cat", "dog")
    assert distribution.probabilities == (0.6, 0.4)


def test_validate_distribution_rejects_probabilities_that_do_not_sum_to_one() -> None:
    with pytest.raises(ValueError, match="sum to 1"):
        validate_distribution(["cat", "dog"], [0.6, 0.5])


def test_validate_distribution_rejects_negative_probabilities() -> None:
    with pytest.raises(ValueError, match="cannot be negative"):
        validate_distribution(["cat", "dog"], [1.1, -0.1])


def test_entropy_bits_for_fair_binary_distribution() -> None:
    assert math.isclose(entropy_bits([0.5, 0.5]), 1.0)

