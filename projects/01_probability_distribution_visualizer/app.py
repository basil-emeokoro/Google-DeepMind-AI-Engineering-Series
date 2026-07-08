from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

PROJECT_ROOT = Path(__file__).resolve().parent
SRC_PATH = PROJECT_ROOT / "src"
if str(SRC_PATH) not in sys.path:
    sys.path.insert(0, str(SRC_PATH))

from probability_visualizer.core import entropy_bits, validate_distribution
from probability_visualizer.explanations import explain_entropy, explain_filter, explain_temperature
from probability_visualizer.exports import distribution_to_json, distribution_to_records
from probability_visualizer.sampling import sample_token, temperature_scale, top_k_filter, top_p_filter


st.set_page_config(
    page_title="Probability Distribution Visualizer",
    page_icon="AI",
    layout="wide",
)


def parse_tokens(raw_tokens: str) -> list[str]:
    return [token.strip() for token in raw_tokens.split(",") if token.strip()]


def parse_probabilities(raw_probabilities: str) -> list[float]:
    return [float(value.strip()) for value in raw_probabilities.split(",") if value.strip()]


st.title("Probability Distribution Visualizer")
st.caption("Explore next-token probability, entropy, temperature, top-k, and top-p sampling.")

with st.sidebar:
    st.header("Vocabulary")
    token_text = st.text_input("Tokens", value="cat, dog, bird, fish")
    probability_text = st.text_input("Probabilities", value="0.40, 0.30, 0.20, 0.10")
    temperature = st.slider("Temperature", min_value=0.1, max_value=2.0, value=1.0, step=0.1)
    strategy = st.selectbox("Sampling strategy", options=["None", "Top-k", "Top-p"])
    top_k = st.number_input("Top-k", min_value=1, max_value=20, value=3, step=1)
    top_p = st.slider("Top-p", min_value=0.1, max_value=1.0, value=0.9, step=0.05)
    seed = st.number_input("Sampling seed", min_value=0, value=42, step=1)

try:
    tokens = parse_tokens(token_text)
    probabilities = parse_probabilities(probability_text)
    base_distribution = validate_distribution(tokens, probabilities)
    active_distribution = temperature_scale(base_distribution, temperature)

    if strategy == "Top-k":
        active_distribution = top_k_filter(active_distribution, int(top_k))
    elif strategy == "Top-p":
        active_distribution = top_p_filter(active_distribution, float(top_p))

    sampled_token = sample_token(active_distribution, seed=int(seed))
    entropy = entropy_bits(active_distribution.probabilities)
    dataframe = pd.DataFrame(distribution_to_records(active_distribution))

    metric_1, metric_2, metric_3 = st.columns(3)
    metric_1.metric("Vocabulary size", len(active_distribution.tokens))
    metric_2.metric("Entropy", f"{entropy:.3f} bits")
    metric_3.metric("Sampled token", sampled_token)

    chart = px.bar(
        dataframe,
        x="token",
        y="probability",
        text="probability",
        title="Active next-token probability distribution",
    )
    chart.update_traces(texttemplate="%{text:.3f}", textposition="outside")
    chart.update_layout(yaxis_range=[0, max(dataframe["probability"].max() * 1.2, 1.0)])
    st.plotly_chart(chart, use_container_width=True)

    st.subheader("Educational interpretation")
    st.write(explain_temperature(temperature))
    st.write(explain_filter(strategy))
    st.write(explain_entropy(entropy, len(active_distribution.tokens)))

    st.subheader("Download sample output")
    csv_data = dataframe.to_csv(index=False)
    json_data = distribution_to_json(active_distribution, sampled_token, entropy)
    download_csv, download_json = st.columns(2)
    download_csv.download_button("Download CSV", csv_data, "probability_distribution.csv", "text/csv")
    download_json.download_button("Download JSON", json_data, "probability_distribution.json", "application/json")

except ValueError as error:
    st.error(str(error))
    st.info("Enter comma-separated tokens and matching comma-separated probabilities that sum to 1.")

