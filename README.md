# Google DeepMind AI Engineering Series

**Building Language Models from First Principles**

![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Streamlit](https://img.shields.io/badge/app-Streamlit-red)
![Docker](https://img.shields.io/badge/docker-ready-blue)
![CI](https://img.shields.io/badge/ci-GitHub%20Actions-lightgrey)

Learn the mathematics. Understand the engineering. Build production-ready AI systems. Share knowledge openly.

## Table of Contents

- [Executive Summary](#executive-summary)
- [Live Demo](#live-demo)
- [Screenshots](#screenshots)
- [Features](#features)
- [Architecture](#architecture)
- [Folder Structure](#folder-structure)
- [Installation](#installation)
- [Local Development](#local-development)
- [Testing](#testing)
- [Deployment](#deployment)
- [Learning Labs](#learning-labs)
- [Project Status](#project-status)
- [Roadmap](#roadmap)
- [References](#references)
- [Citation](#citation)
- [Author](#author)
- [License](#license)

## Executive Summary

This repository is a portfolio-grade educational ecosystem for building language model systems from first principles. It connects mathematical intuition, clean implementation, testing, deployment, responsible AI, and publication-ready documentation.

The first project, **Probability Distribution Visualizer**, demonstrates how next-token probability distributions work in language modelling. Users can define a vocabulary, validate probabilities, inspect entropy, and compare temperature, top-k, and top-p sampling behavior.

## Live Demo

Deployment is not complete yet.

- Live demo: `TODO: add deployed Streamlit/Render URL`
- Project page: [Probability Distribution Visualizer](projects/01_probability_distribution_visualizer/README.md)
- Project status: [PROJECT_STATUS.md](PROJECT_STATUS.md)

## Screenshots

Screenshots will be added after the first hosted deployment.

- `assets/screenshots/probability-visualizer-home.png`
- `assets/screenshots/probability-visualizer-sampling.png`

## Features

- Interactive vocabulary and probability input.
- Probability validation with clear feedback.
- Probability chart using Plotly.
- Entropy calculation with educational explanation.
- Temperature scaling for distribution sharpening or smoothing.
- Top-k sampling.
- Top-p nucleus sampling.
- Simulated next-token prediction.
- Downloadable JSON and CSV sample outputs.
- Unit-tested Python utilities.
- Docker and Render-ready deployment setup.

## Architecture

The repository uses a project-per-app architecture. Shared utilities and design assets live at the root, while each project remains independently runnable and deployable.

```text
google-deepmind-ai-engineering-series/
  docs/
  projects/
    01_probability_distribution_visualizer/
      app.py
      src/probability_visualizer/
      tests/
  shared/
  assets/
  research/
  articles/
```

See [docs/architecture.md](docs/architecture.md) for the full architecture and data flow.

## Folder Structure

```text
docs/                 System design, architecture, deployment, roadmap
projects/             Standalone AI engineering projects
shared/               Future shared utilities, data helpers, components
assets/               Screenshots, diagrams, logos, social images
research/             White papers, slides, posters, datasets
articles/             LinkedIn, Medium, and Dev.to article drafts
.github/              CI, issue templates, PR template, community files
```

## Installation

```bash
git clone https://github.com/basil-emeokoro/Google-DeepMind-AI-Engineering-Series.git
cd Google-DeepMind-AI-Engineering-Series
python -m venv .venv
.venv\Scripts\activate
cd projects/01_probability_distribution_visualizer
python -m pip install -r requirements.txt
```

On macOS or Linux, activate the virtual environment with:

```bash
source .venv/bin/activate
```

## Local Development

Run the first app:

```bash
cd projects/01_probability_distribution_visualizer
streamlit run app.py
```

Open the local URL printed by Streamlit, usually `http://localhost:8501`.

## Testing

```bash
cd projects/01_probability_distribution_visualizer
python -m pytest
```

## Deployment

Render deployment is prepared but not yet executed. Use the first app directory as the service root.

Build command:

```bash
pip install -r requirements.txt
```

Start command:

```bash
streamlit run app.py --server.port $PORT --server.address 0.0.0.0
```

Docker:

```bash
docker compose up --build
```

See [docs/deployment-guide.md](docs/deployment-guide.md).

## Learning Labs

- [Lab 01: Create Your Own Probability Distribution](Labs/01_Create_Your_Own_Probability_Distribution/README.md)

The lab folders preserve official instructional notebooks and add professional learning notes without providing answer keys.

## Project Status

The repository foundation and first app skeleton are complete. Deployment is configured but not live yet. See [PROJECT_STATUS.md](PROJECT_STATUS.md) and [docs/codex-development-log.md](docs/codex-development-log.md) for the current state.

## Roadmap

- Probability Distribution Visualizer.
- N-Gram Language Model Explorer.
- Transformer Attention Explorer.
- Tokenizer Studio.
- Tiny GPT Trainer.
- Language Model Comparison Dashboard.
- Self-Attention Simulator.
- Responsible AI Analyzer.
- Dataset Preparation Toolkit.
- LLM Experiment Tracker.
- AI Deployment Starter Kit.

## References

- Google Skills: Build Your Own Small Language Model course concepts.
- Shannon, C. E. (1948). A Mathematical Theory of Communication.
- Jurafsky, D. and Martin, J. H. Speech and Language Processing.

## Citation

```bibtex
@software{emeokoro_google_deepmind_ai_engineering_series_2026,
  author = {Emeokoro, Basil},
  title = {Google DeepMind AI Engineering Series},
  year = {2026},
  url = {https://github.com/basil-emeokoro/Google-DeepMind-AI-Engineering-Series}
}
```

## Author

Basil Emeokoro

- LinkedIn article: `TODO: add article URL`
- Portfolio: `TODO: add portfolio URL`

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE).
