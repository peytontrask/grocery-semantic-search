from rich.console import Console
from rich.prompt import Prompt
from rich.table import Table

from search import build_index, load_items, load_model, search

console = Console()

CATEGORY_COLORS = {
    "Produce": "green",
    "Dairy & Eggs": "yellow",
    "Meat & Seafood": "red",
    "Bread & Bakery": "orange3",
    "Pantry Staples": "blue",
    "Spices & Seasonings": "magenta",
    "Breakfast & Cereal": "cyan",
    "Snacks": "bright_magenta",
    "Beverages": "bright_blue",
    "Frozen Foods": "bright_cyan",
}


def print_results(results: list[dict]):
    """Display search results in a table.

    Each row is colored based on the product's category to help
    visually distinguish items from different sections of the store.
    """
    table = Table()
    table.add_column("Product")
    table.add_column("Aisle")

    for item in results:
        color = CATEGORY_COLORS.get(item["category"], "white")
        table.add_row(
            f"[{color}]{item['product_name']}[/{color}]",
            f"[{color}]{item['aisle']}[/{color}]",
        )

    console.print(table)


def main():
    console.print("[bold]Loading...[/bold]")
    items = load_items()
    model = load_model()
    index = build_index(model, items)

    console.print("[bold]Grocery Search[/bold]")
    console.print("Type a search term or 'quit' to exit.\n")

    while True:
        try:
            query = Prompt.ask("[bold]Search[/bold]")
        except (EOFError, KeyboardInterrupt):
            console.print("\nGoodbye!")
            break

        if query.strip().lower() in ("quit", "exit", "q"):
            console.print("Goodbye!")
            break

        if not query.strip():
            continue

        results = search(model, index, items, query)
        print_results(results)


if __name__ == "__main__":
    main()
