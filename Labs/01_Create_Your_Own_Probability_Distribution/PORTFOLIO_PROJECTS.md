# Portfolio Projects Inspired by Lab 01

## Table of Contents

- [Beginner](#beginner)
- [Intermediate](#intermediate)
- [Advanced](#advanced)
- [Repository Integration](#repository-integration)

## Beginner

### Probability Distribution Visualizer

- Description: A visual app where users enter words and probabilities, then inspect charts and sampled outputs.
- Skills learned: Probability validation, entropy, Streamlit, charts, testing.
- Deployment ideas: Streamlit Community Cloud, Render, Hugging Face Spaces.
- Future improvements: Add cross-entropy, KL divergence, and classroom presets.

## Intermediate

### Next Word Predictor

- Description: A small app that predicts a next word from handcrafted context-specific distributions.
- Skills learned: Context mapping, weighted sampling, UI state management.
- Deployment ideas: Streamlit or FastAPI with a simple frontend.
- Future improvements: Add user-defined contexts and exportable experiments.

### N-Gram Explorer

- Description: Build simple unigram, bigram, and trigram probability models from sample text.
- Skills learned: Tokenization, frequency counts, conditional probability, smoothing.
- Deployment ideas: Streamlit dashboard with uploaded text files.
- Future improvements: Add perplexity and smoothing comparisons.

### Sampling Playground

- Description: Compare greedy, random, top-k, and top-p decoding over a fixed probability table.
- Skills learned: Decoding algorithms, reproducibility, visualization.
- Deployment ideas: Interactive Streamlit app.
- Future improvements: Add side-by-side sampled sequence traces.

### Temperature Visualizer

- Description: Show how temperature reshapes a distribution before sampling.
- Skills learned: Softmax intuition, distribution transformation, chart animation.
- Deployment ideas: Streamlit or Plotly Dash.
- Future improvements: Add logits and softmax controls.

## Advanced

### Mini GPT

- Description: Train a very small autoregressive model on a tiny dataset.
- Skills learned: PyTorch, embeddings, transformer blocks, training loops.
- Deployment ideas: Notebook plus lightweight inference demo.
- Future improvements: Add experiment tracking and model cards.

### TinyStories Trainer

- Description: Train or fine-tune a small model on TinyStories-style text.
- Skills learned: Dataset preparation, tokenization, evaluation, generation.
- Deployment ideas: Hugging Face Spaces demo.
- Future improvements: Add responsible AI notes and dataset documentation.

### Token Probability Dashboard

- Description: Inspect token probabilities from a model for a given prompt.
- Skills learned: Model inference, tokenization, probability visualization.
- Deployment ideas: Streamlit dashboard backed by a local or hosted model.
- Future improvements: Add prompt comparisons and exportable reports.

### LLM Sampling Simulator

- Description: Simulate decoding settings without requiring a large model.
- Skills learned: Logits, softmax, top-k, top-p, temperature, beam search.
- Deployment ideas: Browser-based app or Streamlit.
- Future improvements: Add classroom exercises and saved scenarios.

### Interactive Decoding Explorer

- Description: Step through token generation one decision at a time.
- Skills learned: Sequence generation, trace visualization, educational UX.
- Deployment ideas: Full-stack app with persisted sessions.
- Future improvements: Add attention and token-level explanations.

## Repository Integration

- Current implementation: [Probability Distribution Visualizer](../../projects/01_probability_distribution_visualizer/README.md)
- Future implementation: `projects/02_ngram_language_model_explorer`
- Future implementation: `projects/03_transformer_attention_explorer`

