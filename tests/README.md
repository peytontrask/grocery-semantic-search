# Tests

## Coverage Philosophy

These tests intentionally do not cover 100% of the codebase. Here's why:

### What we test

- **search.py** - The core search logic is tested because it contains the main business logic (semantic matching, result ranking). These are pure functions that are easy to test with mock data.

### What we don't test

- **main.py** - This is UI/presentation code (REPL loop, rich formatting). Testing it would require mocking console I/O and provides little value. It's better tested manually.

- **load_items()** - This just reads a CSV file. Testing it would be testing Python's csv module, not our code.

- **load_model()** - This is a one-liner that wraps a library call. If sentence-transformers works, this works.

### Guiding principle

Test the logic that could break in meaningful ways. Skip testing glue code, I/O, and library wrappers.
