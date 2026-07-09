# Lesson Note: Probability Distributions for Next-Word Generation

## Table of Contents

- [Introduction](#introduction)
- [Key Concepts](#key-concepts)
- [Important Python Functions](#important-python-functions)
- [Teaching Sequence](#teaching-sequence)
- [Learning Checks](#learning-checks)

## Introduction

This lab introduces one of the central ideas behind language models: a model can represent possible next words as a probability distribution. Instead of always choosing the same word, the system can sample from weighted options to produce varied outputs.

The notebook should be completed by the learner. These notes explain the ideas without solving the student activities.

## Key Concepts

### Probability Distributions

A probability distribution assigns a probability to each possible outcome. For next-word generation, each outcome is a candidate word.

Probabilities must sum to one because the distribution represents all available probability mass across the listed choices. If the total is less than one, some probability mass is unassigned. If the total is greater than one, the values cannot represent valid probabilities.

### Candidate Words

Candidate words are the possible next words the system can choose from. In a real language model, candidates are tokens from a vocabulary. In this lab, the vocabulary is intentionally small so the probability mechanics are visible.

### Sampling

Sampling means selecting an item according to its assigned probability. A word with a larger probability should be selected more often over many trials, but lower-probability words can still appear.

### Stochastic Generation

Stochastic generation uses randomness. The same input can produce different outputs because the next word is sampled from a distribution.

### Deterministic Generation

Deterministic generation always follows a fixed rule, such as selecting the highest-probability candidate. This is easier to reproduce, but it can be less diverse.

### Context Sensitivity

Context affects which words are plausible. In modern language models, the preceding text changes the probability distribution over the next token.

## Important Python Functions

### `random.choices()`

Python's `random.choices()` function selects one or more items from a population. When used with `weights`, items with larger weights are more likely to be selected.

Conceptually:

```python
random.choices(candidate_words, weights=probabilities, k=1)
```

This means: choose one word from `candidate_words`, using `probabilities` as the relative likelihood of each word.

### Weights

Weights control relative preference. They do not have to be normalized for `random.choices()`, but treating them as probabilities is useful for learning because it mirrors language model distributions.

### Probability Distributions

In this lab, each candidate word receives a probability. The learner should check whether those probabilities form a valid distribution.

### Why Probabilities Must Sum to One

The total probability across all possible listed outcomes should equal one. This makes the distribution interpretable: each value is a share of the full decision space.

### Why Impossible Words Receive Tiny Probabilities

Real language models often assign very small probabilities to unlikely tokens rather than exact zero. Tiny nonzero probabilities preserve flexibility and avoid overly brittle behavior, especially when context changes.

## Teaching Sequence

1. Introduce candidate words.
2. Assign probabilities.
3. Validate the distribution.
4. Compare deterministic selection with random sampling.
5. Discuss how context changes the distribution.
6. Connect the exercise to next-token prediction in language models.

## Learning Checks

- Can the learner explain why a probability distribution sums to one?
- Can the learner distinguish deterministic from stochastic generation?
- Can the learner explain why a low-probability word can still be sampled?
- Can the learner connect candidate words in the lab to tokens in a language model?

