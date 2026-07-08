"""Core probability utilities for language-model sampling demos."""

from __future__ import annotations

from dataclasses import dataclass
import math


@dataclass(frozen=True)
class Distribution:
    """A validated discrete probability distribution."""

    tokens: tuple[str, ...]
    probabilities: tuple[float, ...]

    def as_pairs(self) -> list[tuple[str, float]]:
        return list(zip(self.tokens, self.probabilities, strict=True))


def normalize(values: list[float] | tuple[float, ...]) -> tuple[float, ...]:
    """Return values normalized to sum to one."""

    total = sum(values)
    if total <= 0:
        raise ValueError("At least one probability mass value must be positive.")
    return tuple(float(value) / total for value in values)


def validate_distribution(
    tokens: list[str] | tuple[str, ...],
    probabilities: list[float] | tuple[float, ...],
    *,
    tolerance: float = 1e-6,
) -> Distribution:
    """Validate tokens and probabilities as a discrete distribution."""

    cleaned_tokens = tuple(token.strip() for token in tokens if token.strip())
    cleaned_probabilities = tuple(float(probability) for probability in probabilities)

    if not cleaned_tokens:
        raise ValueError("Enter at least one vocabulary token.")
    if len(cleaned_tokens) != len(cleaned_probabilities):
        raise ValueError("The number of tokens must match the number of probabilities.")
    if len(set(cleaned_tokens)) != len(cleaned_tokens):
        raise ValueError("Vocabulary tokens must be unique.")
    if any(math.isnan(value) or math.isinf(value) for value in cleaned_probabilities):
        raise ValueError("Probabilities must be finite numbers.")
    if any(value < 0 for value in cleaned_probabilities):
        raise ValueError("Probabilities cannot be negative.")

    total = sum(cleaned_probabilities)
    if not math.isclose(total, 1.0, abs_tol=tolerance):
        raise ValueError(f"Probabilities must sum to 1. Current sum is {total:.6f}.")

    return Distribution(tokens=cleaned_tokens, probabilities=cleaned_probabilities)


def entropy_bits(probabilities: list[float] | tuple[float, ...]) -> float:
    """Calculate Shannon entropy in bits."""

    return -sum(probability * math.log2(probability) for probability in probabilities if probability > 0)

