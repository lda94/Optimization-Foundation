# Day 3 — Classes, Modules & Files

## Daily Summary
- Read Python Tutorial sections 6 (modules), 9 (classes), and 7.2 (reading/writing files and JSON).
- Created a project virtual environment (`.venv`), installed `numpy`, generated `requirements.txt`, and excluded `.venv/` via `.gitignore`.
- Built `class Graph` in `day03/graph.py` using a nested adjacency dictionary `{node: {neighbor: weight}}` to model weighted undirected graphs.
- Implemented `add_edge`, `neighbors`, `nodes`, `to_json`, and the `@classmethod` `from_json` using `with open(...)` and the `json` module.
- Verified with `assert` tests that saving a graph to JSON and loading it back reconstructs an identical graph.

## Self-Check
- **What `self` refers to:** The specific object instance on which a method is being called (passed automatically as the first argument).
- **Instance attribute vs. class attribute:** Instance attributes (like `self.adj` inside `__init__`) belong to one specific object, while class attributes are defined directly on the class and shared across all instances.
- **Why use a virtual environment:** It isolates a project's dependencies and package versions from the global Python installation so different projects do not conflict.