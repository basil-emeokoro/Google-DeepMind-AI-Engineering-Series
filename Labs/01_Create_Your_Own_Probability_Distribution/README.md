# Lab 01: Create Your Own Probability Distribution

![Notebook](https://img.shields.io/badge/format-Jupyter%20Notebook-orange)
![Python](https://img.shields.io/badge/python-3.11%2B-blue)
![Status](https://img.shields.io/badge/status-learning%20asset-lightgrey)

This folder professionalizes the official Google DeepMind lab notebook as a reusable learning asset. It preserves the original student exercise while adding teaching notes, engineering context, research references, and portfolio pathways.

> This repository does not provide hidden solutions or completed student answers for the lab.

## Table of Contents

- [Lab Overview](#lab-overview)
- [Learning Objectives](#learning-objectives)
- [Concepts Covered](#concepts-covered)
- [Required Tools](#required-tools)
- [Expected Outcomes](#expected-outcomes)
- [Folder Structure](#folder-structure)
- [Launch in Colab](#launch-in-colab)
- [Execute Locally](#execute-locally)
- [Repository Navigation](#repository-navigation)
- [Related Projects](#related-projects)
- [References](#references)

## Lab Overview

This lab introduces probability distributions for simple next-word generation. Learners work with candidate words, assign likelihoods, and observe how deterministic and stochastic generation can produce different text outcomes.

The notebook remains the primary learning artifact. The surrounding Markdown files explain the concepts without replacing the student activities.

## Learning Objectives

- Understand how a set of candidate words can form a probability distribution.
- Explain why probabilities should sum to one.
- Use weighted random sampling to select a candidate word.
- Compare deterministic and stochastic generation.
- Connect a simple probability exercise to modern language model inference.

## Concepts Covered

- Candidate words.
- Probability distributions.
- Weighted sampling.
- Deterministic next-word selection.
- Stochastic text generation.
- Context-sensitive word choice.
- Foundations for logits, softmax, temperature, top-k, and top-p decoding.

## Required Tools

- Google Colab or JupyterLab.
- Python 3.11 or newer for local execution.
- A browser capable of opening `.ipynb` notebooks.

## Expected Outcomes

After completing the lab independently, learners should be able to describe how a model can choose among possible next words using probabilities, and why sampling strategies affect generated text.

## Folder Structure

```text
01_Create_Your_Own_Probability_Distribution/
  notebook/
    gdm_lab_1_1_create_your_own_probability_distribution.ipynb
  README.md
  LESSON_NOTE.md
  ENGINEERING_NOTES.md
  RESEARCH_NOTES.md
  PORTFOLIO_PROJECTS.md
  REFERENCES.md
  assets/
  outputs/
  screenshots/
```

## Launch in Colab

1. Open Google Colab.
2. Choose **File > Upload notebook**.
3. Upload `notebook/gdm_lab_1_1_create_your_own_probability_distribution.ipynb`.
4. Work through the notebook cells independently.

## Execute Locally

```bash
cd Labs/01_Create_Your_Own_Probability_Distribution
jupyter lab notebook/gdm_lab_1_1_create_your_own_probability_distribution.ipynb
```

If Jupyter is not installed:

```bash
python -m pip install jupyterlab
```

## Repository Navigation

- [Lesson note](LESSON_NOTE.md)
- [Engineering notes](ENGINEERING_NOTES.md)
- [Research notes](RESEARCH_NOTES.md)
- [Portfolio projects](PORTFOLIO_PROJECTS.md)
- [References](REFERENCES.md)

## Related Projects

- [Probability Distribution Visualizer](../../projects/01_probability_distribution_visualizer/README.md)
- Future project: N-Gram Language Model Explorer
- Future project: Sampling Playground
- Future project: Interactive Decoding Explorer

## References

See [REFERENCES.md](REFERENCES.md).

