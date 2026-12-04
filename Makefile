.PHONY: install lint format format-check test refactor all run-api

install:
	uv sync --locked

lint:
	uv run pylint --recursive=y mylib cli api tests

format:
	uv run black .

format-check:
	uv run black --check .

test:
	uv run pytest --cov=mylib --cov=cli --cov=api --cov-report=term-missing --cov-fail-under=80

refactor: format lint

all: install format-check lint test

run-api:
	uv run uvicorn api.api:app --reload
