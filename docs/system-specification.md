# System Specification

## Project Background

The Google DeepMind AI Engineering Series is an educational portfolio repository inspired by small language model learning labs. It is designed to show how language model concepts progress from mathematical foundations to working software and deployment.

## Objectives

- Build a sequence of standalone AI engineering projects.
- Explain the mathematical ideas behind each implementation.
- Keep projects beginner-readable and production-structured.
- Provide tests, Docker support, CI, and deployment guidance.
- Prepare articles, research notes, and future teaching materials.

## Target Users

- Students learning language model engineering.
- Software engineers transitioning into AI engineering.
- Educators who need visual demonstrations.
- Researchers who want lightweight reproducible examples.
- Portfolio reviewers evaluating practical AI implementation skills.

## Functional Requirements

The first project must:

- Accept vocabulary tokens and probabilities.
- Validate probability length, values, and total mass.
- Visualize a probability distribution.
- Simulate next-token prediction.
- Support temperature scaling.
- Support top-k and top-p sampling.
- Calculate entropy.
- Explain outputs in educational language.
- Export sample outputs as JSON and CSV.

## Non-Functional Requirements

- Modular Python functions with type hints.
- Clear error messages for invalid input.
- Unit tests for core probability and sampling logic.
- No hardcoded secrets.
- Deployment-compatible Streamlit configuration.
- Documentation that explains why the design works.
- Future-ready folder structure for additional projects.

## Technology Stack

- Python 3.11 or newer.
- Streamlit for the first interactive app.
- Plotly for charts.
- Pandas for tabular exports.
- Pytest for tests.
- Docker for containerized execution.
- GitHub Actions for CI.

## Deployment Strategy

The first app is prepared for:

- Local Streamlit execution.
- Docker Compose.
- Render web service deployment.
- Future Streamlit Cloud, Railway, and Hugging Face Spaces deployment.

## Future Project Expansion Plan

Each future project should contain:

- A local app entry point.
- `src/` package code.
- Tests.
- README.
- Math notes.
- Deployment notes.
- Screenshots and demo artifacts.
- Article and research materials where appropriate.

