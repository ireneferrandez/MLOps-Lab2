[![CI](https://github.com/ireneferrandez/MLOps-Lab2/actions/workflows/CI.yml/badge.svg)](https://github.com/ireneferrandez/MLOps-Lab2/actions/workflows/CI.yml)

# MLOps-Lab1

First stage of an image classification project (MLOps subject). In this lab
the "classifier" chooses a random class; the focus is on the project
organization, testing and Continuous Integration.

## Features
- **Logic** (`mylib`): random class prediction, resizing and grayscale conversion.
- **CLI** (`cli`, click): interact with the logic from the terminal.
- **API** (`api`, FastAPI): `/`, `/health`, `/predict`, `/resize`, `/grayscale`.
- **Tests** (`tests`): pytest, with coverage, for logic, CLI and API.
- **Tooling**: uv (versions pinned in `uv.lock`), black, pylint, Makefile.
- **CI**: GitHub Actions runs format check, lint and tests on every push.

## Project structure
```
.github/workflows/CI.yml
api/  cli/  mylib/  templates/  tests/
Makefile  pyproject.toml  uv.lock  .python-version
```

## Setup
```bash
uv sync
```

## Usage
```bash
# CLI
uv run python -m cli.cli predict image.jpg
uv run python -m cli.cli resize image.jpg 100 100 -o small.jpg
uv run python -m cli.cli grayscale image.jpg

# API (http://localhost:8000, docs in /docs)
make run-api
curl -F "file=@image.jpg" http://localhost:8000/predict
curl -F "file=@image.jpg" -F "width=100" -F "height=100" \
     http://localhost:8000/resize --output small.jpg
```

## Development
| Command             | Description                              |
|---------------------|------------------------------------------|
| `make install`      | Install dependencies (`uv sync --locked`)|
| `make format`       | Format the code with black               |
| `make format-check` | Check the format without modifying       |
| `make lint`         | Lint with pylint                         |
| `make test`         | Run tests with coverage                  |
| `make refactor`     | Format + lint                            |
| `make all`          | Install, format check, lint and test     |
