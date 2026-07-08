# Architecture

## Repository-Level Architecture

The repository uses a modular multi-project structure. Each project lives under `projects/` and should be independently runnable, testable, and deployable. Shared material lives at the root only when it is genuinely reusable across projects.

```text
docs/       Cross-project documentation
projects/   Standalone AI engineering apps
shared/     Reusable utilities, datasets, and UI components
assets/     Screenshots, diagrams, logos, banners
research/   Papers, slides, posters, datasets
articles/   LinkedIn, Medium, and Dev.to drafts
```

## Individual Project Architecture

The first project follows a compact app-package-test structure:

```text
01_probability_distribution_visualizer/
  app.py
  src/probability_visualizer/
    core.py
    sampling.py
    explanations.py
    exports.py
  tests/
```

`app.py` handles Streamlit interaction. The `src/` package contains pure Python logic that can be tested without launching Streamlit.

## Probability Visualizer Data Flow

1. The user enters tokens and probability values.
2. `core.validate_distribution` checks shape, numeric validity, non-negativity, and sum.
3. The app applies optional temperature scaling.
4. Sampling filters are applied through top-k or top-p utilities.
5. Entropy is calculated from the active distribution.
6. The app renders a chart, educational explanation, sampled token, and downloads.

```mermaid
flowchart LR
  A["User vocabulary and probabilities"] --> B["Validation"]
  B --> C["Temperature scaling"]
  C --> D["Top-k or top-p filter"]
  D --> E["Entropy and sampling"]
  E --> F["Chart, explanation, downloads"]
```

## Future Scaling Strategy

Future apps should follow the same structure:

- Keep app code thin.
- Put mathematical logic in testable modules.
- Add `math/` notes for first-principles derivations.
- Add project-specific Docker and deployment files.
- Promote shared code only after at least two projects need it.

## Deployment Architecture

The initial deployment model is a single Streamlit web service:

```text
Browser -> Streamlit app -> Python probability utilities
```

Render, Railway, and Hugging Face Spaces can all run the same app with minor platform-specific configuration. Docker provides a consistent fallback for local and cloud deployment.

