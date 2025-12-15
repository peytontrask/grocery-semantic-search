"""Tests for the search module.

These tests verify the core semantic search functionality:
- That search returns relevant results based on meaning, not just keywords
- That the top_k parameter correctly limits the number of results
"""

from search import build_index, load_model, search


def test_search_returns_results():
    """Verify semantic search finds related items.

    Searching for 'fruit' should return 'Bananas' as the top result
    since bananas are semantically related to fruit.
    """
    model = load_model()
    items = [
        {"product_name": "Bananas", "category": "Produce", "aisle": "1"},
        {"product_name": "Milk", "category": "Dairy & Eggs", "aisle": "2"},
    ]
    index = build_index(model, items)

    results = search(model, index, items, "fruit")

    assert len(results) > 0
    assert results[0]["product_name"] == "Bananas"


def test_search_respects_top_k():
    """Verify top_k limits the number of results returned."""
    model = load_model()
    items = [
        {"product_name": "Apple", "category": "Produce", "aisle": "1"},
        {"product_name": "Orange", "category": "Produce", "aisle": "2"},
        {"product_name": "Banana", "category": "Produce", "aisle": "3"},
    ]
    index = build_index(model, items)

    results = search(model, index, items, "fruit", top_k=2)

    assert len(results) == 2
