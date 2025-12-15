import csv
from pathlib import Path

from sentence_transformers import SentenceTransformer

# Path relative to this file, so it works regardless of working directory
DATA_FILE = Path(__file__).parent / "data" / "grocery_items.csv"


def load_items() -> list[dict]:
    """Load all grocery items from CSV."""
    items = []
    with open(DATA_FILE, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            items.append(row)
    return items


def load_model() -> SentenceTransformer:
    """Load the embedding model. Called once at startup."""
    return SentenceTransformer("all-MiniLM-L6-v2")


def build_index(model: SentenceTransformer, items: list[dict]):
    """Pre-compute embeddings for all product names."""
    product_names = [item["product_name"] for item in items]
    return model.encode(product_names)


def search(
    model: SentenceTransformer, index, items: list[dict], query: str, top_k: int = 5
) -> list[dict]:
    """Find items semantically similar to query."""
    query_embedding = model.encode(query)
    similarities = model.similarity(query_embedding, index)[0]
    top_indices = similarities.argsort(descending=True)[:top_k]
    return [items[i] for i in top_indices]
