from __future__ import annotations

import math

from probability_visualizer.core import Distribution, validate_distribution
from probability_visualizer.sampling import sample_token, temperature_scale, top_k_filter, top_p_filter


def test_temperature_below_one_sharpens_distribution() -> None:
    distribution = validate_distribution(["a", "b"], [0.7, 0.3])

    adjusted = temperature_scale(distribution, 0.5)

    assert adjusted.probabilities[0] > distribution.probabilities[0]
    assert math.isclose(sum(adjusted.probabilities), 1.0)


def test_top_k_filter_keeps_highest_k_tokens() -> None:
    distribution = validate_distribution(["a", "b", "c"], [0.6, 0.3, 0.1])

    filtered = top_k_filter(distribution, 2)

    assert filtered.tokens == ("a", "b")
    assert math.isclose(sum(filtered.probabilities), 1.0)


def test_top_p_filter_keeps_smallest_cumulative_set() -> None:
    distribution = validate_distribution(["a", "b", "c", "d"], [0.5, 0.2, 0.2, 0.1])

    filtered = top_p_filter(distribution, 0.7)

    assert filtered.tokens == ("a", "b")
    assert math.isclose(sum(filtered.probabilities), 1.0)


def test_sample_token_is_reproducible_with_seed() -> None:
    distribution = Distribution(tokens=("a", "b"), probabilities=(0.5, 0.5))

    assert sample_token(distribution, seed=1) == sample_token(distribution, seed=1)

