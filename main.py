from rich.console import Console
from rich.prompt import Prompt

console = Console()


def main():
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

        # TODO: implement search
        console.print(f"You searched for: {query}")


if __name__ == "__main__":
    main()
