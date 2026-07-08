# Contributing

Thank you for considering a contribution to the Google DeepMind AI Engineering Series.

## Local setup

1. Fork and clone the repository.
2. Create a virtual environment.
3. Install the first app dependencies:

```bash
cd projects/01_probability_distribution_visualizer
python -m pip install -r requirements.txt
```

4. Run tests:

```bash
python -m pytest
```

## Development standards

- Keep each project independently deployable.
- Prefer clear, typed Python functions for reusable logic.
- Add tests for mathematical behavior and sampling edge cases.
- Avoid committing secrets, private datasets, or generated output files.
- Document why an approach was chosen, not only how to run it.

## Pull requests

Use a focused branch and describe:

- The problem being solved.
- The implementation approach.
- Tests or checks performed.
- Any deployment or documentation impact.

