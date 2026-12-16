# Job search agent (working name)

A single-user assistant for a job search: interview practice grounded in the owner's own notes,
write-ups and codebases, and job-search support (listings, company research, cover letters).

Status: early build. The first part being built is project defence practice, in which a model
interviews the user about a project they built.

## Set-up

The project uses [uv](https://docs.astral.sh/uv/) and Python 3.11.

```bash
uv sync                 # create .venv and install from uv.lock
cp .env.example .env    # then fill in the key
uv run pytest           # run the tests
uv run ruff check .     # lint
```

## Configuration and personal data

Nothing personal is tracked in this repository. The owner's profile, the criteria used to rank
companies, and the personal prompt wording for cover letters and company research live in a private
folder outside it. The app reads that folder's location from an environment variable and falls back
to the fictional example config and sample corpus in `examples/`, so the project runs without any
private material.
