"""Export helpers for visualizer sample outputs."""

from __future__ import annotations

import json

from .core import Distribution


def distribution_to_records(distribution: Distribution) -> list[dict[str, float | str]]:
    return [
        {"token": token, "probability": probability}
        for token, probability in distribution.as_pairs()
    ]


def distribution_to_json(distribution: Distribution, sampled_token: str, entropy: float) -> str:
    payload = {
        "distribution": distribution_to_records(distribution),
        "sampled_token": sampled_token,
        "entropy_bits": entropy,
    }
    return json.dumps(payload, indent=2)

