"""Educational language for probability visualizer outputs."""

from __future__ import annotations


def explain_entropy(entropy: float, vocabulary_size: int) -> str:
    if vocabulary_size <= 1:
        return "With one token, the model has no uncertainty because there is only one possible next word."
    if entropy < 1:
        return "Entropy is low, so the distribution is confident and concentrated on a small number of tokens."
    if entropy < 2:
        return "Entropy is moderate, so the model has a few plausible next-token choices."
    return "Entropy is high, so probability mass is spread across many tokens and the prediction is more uncertain."


def explain_temperature(temperature: float) -> str:
    if temperature < 1:
        return "A temperature below 1 sharpens the distribution and makes high-probability tokens more dominant."
    if temperature > 1:
        return "A temperature above 1 smooths the distribution and gives lower-probability tokens more chance."
    return "A temperature of 1 leaves the original probability distribution unchanged."


def explain_filter(strategy: str) -> str:
    if strategy == "Top-k":
        return "Top-k sampling keeps only the k most likely tokens before sampling."
    if strategy == "Top-p":
        return "Top-p sampling keeps the smallest set of likely tokens whose cumulative probability reaches p."
    return "No sampling filter is applied, so every token remains eligible."

