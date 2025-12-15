setup:
	uv sync

run:
	uv run python main.py

test:
	uv run pytest --cov=. --cov-report=term-missing

lint:
	uv run ruff check .

format:
	uv run ruff format .

full:
	make format lint test
