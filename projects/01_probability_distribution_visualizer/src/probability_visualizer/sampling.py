"""Sampling strategies used in next-token prediction demos."""

from __future__ import annotations

import math
import random

from .core import Distribution, normalize


def temperature_scale(distribution: Distribution, temperature: float) -> Distribution:
    """Scale probabilities with temperature and return a normalized distribution."""

    if temperature <= 0:
        raise ValueError("Temperature must be greater than 0.")

    adjusted = [probability ** (1.0 / temperature) for probability in distribution.probabilities]
    return Distribution(tokens=distribution.tokens, probabilities=normalize(adjusted))


def top_k_filter(distribution: Distribution, k: int) -> Distribution:
    """Keep the k most likely tokens and renormalize."""

    if k <= 0:
        raise ValueError("k must be at least 1.")
    if k > len(distribution.tokens):
        raise ValueError("k cannot exceed the vocabulary size.")

    ranked = sorted(distribution.as_pairs(), key=lambda pair: pair[1], reverse=True)
    selected = ranked[:k]
    tokens = tuple(token for token, _ in selected)
    probabilities = normalize([probability for _, probability in selected])
    return Distribution(tokens=tokens, probabilities=probabilities)


def top_p_filter(distribution: Distribution, p: float) -> Distribution:
    """Keep the smallest likely-token set whose cumulative probability reaches p."""

    if p <= 0 or p > 1:
        raise ValueError("p must be greater than 0 and less than or equal to 1.")

    ranked = sorted(distribution.as_pairs(), key=lambda pair: pair[1], reverse=True)
    selected: list[tuple[str, float]] = []
    cumulative = 0.0
    for token, probability in ranked:
        selected.append((token, probability))
        cumulative += probability
        if cumulative >= p:
            break

    tokens = tuple(token for token, _ in selected)
    probabilities = normalize([probability for _, probability in selected])
    return Distribution(tokens=tokens, probabilities=probabilities)


def sample_token(distribution: Distribution, seed: int | None = None) -> str:
    """Sample one token from a validated distribution."""

    rng = random.Random(seed)
    draw = rng.random()
    cumulative = 0.0
    for token, probability in distribution.as_pairs():
        cumulative += probability
        if draw <= cumulative:
            return token
    return distribution.tokens[-1]


def perplexity_from_entropy(entropy: float) -> float:
    """Convert entropy in bits to perplexity."""

    return math.pow(2.0, entropy)

