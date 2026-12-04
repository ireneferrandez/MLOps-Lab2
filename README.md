[![CI](https://github.com/ireneferrandez/MLOps-Lab2/actions/workflows/CI.yml/badge.svg)](https://github.com/ireneferrandez/MLOps-Lab2/actions/workflows/CI.yml)

# MLOps-Lab2

Second stage of an image classification project (MLOps subject). This lab builds on Lab 1 by adding Docker containerization, a decoupled Gradio web GUI, and an automated Continuous Integration and Continuous Deployment (CI/CD) pipeline to Render using GitHub Actions.

## Live Services

- **Backend API (FastAPI on Render):** https://mlops-lab2-api-latest.onrender.com
- **API Interactive Docs (Swagger UI):** https://mlops-lab2-api-latest.onrender.com/docs
- **Frontend GUI (Gradio on Render):** <URL-DE-TU-GUI-EN-RENDER>
- **Docker Hub Repository:** `ireneferrandez/mlops-lab2-api` (`latest` and commit SHA tags)

## Features

- **Logic (`mylib`):** random class prediction, image resizing, and grayscale conversion.
- **CLI (`cli`, click):** interact with the core logic directly from the terminal.
- **Backend API (`api`, FastAPI):** REST endpoints `/`, `/health`, `/predict`, `/resize`, and `/grayscale`.
- **Frontend GUI (`gui`, Gradio):** standalone web interface decoupled from core project code, communicating with the backend over HTTP via the `API_URL` environment variable.
- **Containerization (`Dockerfile` & `.dockerignore`):** multi-stage Docker build using `uv` and running under a non-root user (`appuser`).
- **Tests (`tests`):** automated test suite with `pytest` and coverage verification for logic, CLI, and API.
- **Tooling:** `uv` (locked dependencies in `uv.lock`), `black`, `pylint`, and `Makefile`.
- **CI/CD (`GitHub Actions`):**
  1. `build`: runs dependency checks, format check, lint, and tests on every push and pull request.
  2. `docker`: builds and pushes the multi-stage Docker image to Docker Hub on pushes to `main`.
  3. `deploy-backend`: triggers the Render deploy hook for the FastAPI service.
  4. `deploy-gui`: triggers the Render deploy hook for the Gradio GUI service once the backend deployment is triggered.

## Project Structure

```text
MLOps-Lab2/
├── .github/
│   └── workflows/
│       └── ci.yml          # CI/CD pipeline (test -> docker -> deploy-backend -> deploy-gui)
├── api/                    # FastAPI application
├── cli/                    # Click command-line interface
├── gui/
│   ├── app.py              # Gradio web interface
│   └── requirements.txt    # Minimal dependencies for the GUI service
├── mylib/                  # Core image processing and prediction logic
├── tests/                  # Unit and integration tests
├── .dockerignore           # Files excluded from Docker build context
├── Dockerfile              # Multi-stage production container definition
├── Makefile                # Automation commands (install, format-check, lint, test)
├── pyproject.toml          # Project metadata and tool configurations
└── uv.lock                 # Reproducible dependency lockfile
