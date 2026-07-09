# Engineering Notes: From Lab Probability to LLM Inference

## Table of Contents

- [Overview](#overview)
- [Logits](#logits)
- [Softmax](#softmax)
- [Sampling](#sampling)
- [Greedy Decoding](#greedy-decoding)
- [Beam Search](#beam-search)
- [Top-k Sampling](#top-k-sampling)
- [Top-p Sampling](#top-p-sampling)
- [Temperature](#temperature)
- [Inference](#inference)
- [Connection to Project 01](#connection-to-project-01)

## Overview

The lab uses a small list of words and probabilities. Modern language models use the same basic idea at much larger scale: at each generation step, the model estimates a score for every token in its vocabulary, converts those scores into probabilities, and selects the next token.

## Logits

Logits are raw model scores before they become probabilities. A model does not directly output final words; it outputs numerical scores over tokens. Higher logits generally mean the model considers a token more likely in the current context.

## Softmax

Softmax converts logits into a probability distribution. It exponentiates scores and normalizes them so all token probabilities sum to one.

In the lab, probabilities are supplied directly. In a real LLM, probabilities are usually produced by applying softmax to logits.

## Sampling

Sampling chooses a token from the probability distribution. This is the scaled-up version of selecting a candidate word with `random.choices()`.

Sampling is useful when varied, creative, or human-like generation is desired.

## Greedy Decoding

Greedy decoding always selects the highest-probability token. It is deterministic and efficient, but it can produce repetitive or less creative text.

The lab's deterministic generation concept maps directly to greedy decoding.

## Beam Search

Beam search keeps several candidate sequences at once and expands the most promising ones. It is common in tasks where globally coherent sequences matter, such as translation or structured generation.

Beam search is more expensive than greedy decoding because it tracks multiple paths.

## Top-k Sampling

Top-k sampling keeps only the `k` most likely tokens before sampling. This prevents very unlikely tokens from being selected while preserving some randomness.

## Top-p Sampling

Top-p, or nucleus sampling, keeps the smallest set of high-probability tokens whose cumulative probability reaches a threshold `p`. It adapts the number of eligible tokens to the shape of the distribution.

## Temperature

Temperature changes the sharpness of the distribution.

- Lower temperature makes high-probability tokens more dominant.
- Higher temperature spreads probability mass more evenly.

Temperature is one of the most common inference controls in production LLM applications.

## Inference

Inference is the process of using a trained model to generate predictions. In language models, inference repeatedly:

1. Reads the current context.
2. Produces logits.
3. Converts logits to probabilities.
4. Applies decoding settings.
5. Selects the next token.
6. Appends the token to the context.

## Connection to Project 01

The repository's [Probability Distribution Visualizer](../../projects/01_probability_distribution_visualizer/README.md) turns this lab's core idea into a deployable Streamlit application. It adds validation, entropy, temperature, top-k, top-p, charting, and downloadable outputs.

