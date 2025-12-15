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
