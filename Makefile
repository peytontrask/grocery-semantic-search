make setup:
	uv sync

make run:
	uv run python main.py

make test:
	uv run pytest --cov=. --cov-report=term-missing
