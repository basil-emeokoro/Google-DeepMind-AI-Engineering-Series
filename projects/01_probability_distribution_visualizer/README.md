# Probability Distribution Visualizer

![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Streamlit](https://img.shields.io/badge/app-Streamlit-red)
![Docker](https://img.shields.io/badge/docker-ready-blue)
![Tests](https://img.shields.io/badge/tests-pytest-green)

An interactive educational app for understanding probability distributions in next-token language modelling.

## Features

- Enter a small vocabulary and matching probabilities.
- Validate that probabilities sum to 1.
- Visualize the active distribution.
- Adjust temperature.
- Apply top-k and top-p sampling.
- Simulate next-token prediction.
- Calculate entropy.
- Download sample outputs.

## Why It Matters

Language models do not choose the next word directly. They estimate a probability distribution over possible next tokens, then a decoding strategy selects one token. This app makes that invisible step visible.

## Run Locally

```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Run Tests

```bash
python -m pytest
```

## Deploy on Render

- Root directory: `projects/01_probability_distribution_visualizer`
- Build command: `pip install -r requirements.txt`
- Start command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`

## Architecture

`app.py` handles the Streamlit interface. Pure probability logic lives in `src/probability_visualizer/` and is covered by unit tests.

