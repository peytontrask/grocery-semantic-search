# Grocery Search

A Python CLI tool that searches through grocery item data and displays results in a formatted terminal output.

## Purpose

This project demonstrates Python development skills including:
- Command-line interface design
- Data parsing and search functionality
- Formatted terminal output
- Clean project structure with modern Python tooling

## Features

- Search for food items by name
- Colorize item details including category and aisle location
- Pretty-printed terminal output

## Prerequisites

- Python 3.13+
- [uv](https://docs.astral.sh/uv/) (recommended) or pip

## Setup

1. Clone the repository:
   ```bash
   git clone <repository-url>
   cd search-project
   ```

2. Create a virtual environment and install dependencies:
   ```bash
   uv sync
   ```

## Usage

Run the program:
```bash
uv run python main.py
```

Enter a food-related search term when prompted to find matching items in the grocery database.

## Project Structure

```
search-project/
├── main.py      # Entry point, REPL loop, display logic
├── search.py    # Data loading and search functions
├── tests/       # Unit tests
│   └── test_search.py
└── data/
    └── grocery_items.csv
```

The code is split into two modules to separate concerns:

- **main.py** - Handles user interaction and presentation: the REPL loop, category-colored table output using rich. Tested manually or with integration tests.
- **search.py** - Handles data loading and semantic search using sentence-transformers. Embeds product names at startup and finds similar items via cosine similarity. Easy to unit test with no UI dependencies.
- **tests/** - Conventional location for pytest. Contains unit tests for the search logic.

## Data

The project includes a dataset of 250 grocery items in `data/grocery_items.csv` with the following categories:
- Produce
- Dairy & Eggs
- Meat & Seafood
- Bread & Bakery
- Pantry Staples
- Spices & Seasonings
- Breakfast & Cereal
- Snacks
- Beverages
- Frozen Foods

## Development Journey

This project was built iteratively with AI assistance (Claude), with a focus on understanding each decision:

### Tooling Setup
- **uv** for fast Python package management (`uv add`, `uv sync`, `uv run`)
- **Makefile** for common commands: `make run`, `make test`, `make lint`, `make format`
- **ruff** for linting and formatting (replaces flake8, black, isort)
- **pytest + pytest-cov** for testing with coverage reports
- **VS Code integration** via `.vscode/settings.json` to auto-activate the virtual environment

### Architecture Decisions
- **Two-file structure** (`main.py` + `search.py`) chosen over a `src/` folder for simplicity at this project size
- **Separation of concerns**: UI/presentation in `main.py`, pure logic in `search.py` for testability
- **Semantic search** using sentence-transformers instead of keyword matching, enabling queries like "fruit" to find "Bananas"
- **Pre-computed embeddings** at startup for fast search response in the REPL

### Key Patterns
- `Path(__file__).parent` for reliable file paths regardless of working directory
- Category-to-color mapping for visually distinguishing product types in output
- `top_k` parameter following the k-nearest neighbors convention
- Minimal unit tests covering core search logic only, with intentional gaps documented in `tests/README.md`
