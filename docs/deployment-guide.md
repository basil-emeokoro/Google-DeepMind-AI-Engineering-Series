# Deployment Guide

## Local Streamlit

```bash
cd projects/01_probability_distribution_visualizer
python -m pip install -r requirements.txt
streamlit run app.py
```

## Docker

From the repository root:

```bash
docker compose up --build
```

The app will listen on `http://localhost:8501`.

## Render

Create a new Render Web Service.

- Root directory: `projects/01_probability_distribution_visualizer`
- Runtime: Python
- Build command: `pip install -r requirements.txt`
- Start command: `streamlit run app.py --server.port $PORT --server.address 0.0.0.0`

Alternatively, use the root-level `render.yaml` blueprint, which points Render at the first app directory.

Do not mark the app as deployed in the README until the service has a working public URL.

## Railway

Use the same app root and commands as Render. Set the service port through Railway's generated `PORT` environment variable.

## Hugging Face Spaces

Create a Streamlit Space and copy the first app folder contents into the Space root. Keep `requirements.txt` and `app.py` at the Space root.

## Streamlit Cloud

Set the main file path to:

```text
projects/01_probability_distribution_visualizer/app.py
```

Install dependencies from the project requirements file.
