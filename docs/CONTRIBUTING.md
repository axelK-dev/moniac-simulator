
# Contributing Guide

Thanks for your interest in improving the MONIAC Simulator Game! This project is designed for learning, modularity, and playful systems thinking.

## Getting Started
1. **Clone** the repo and ensure Python 3.x is installed.
2. Run the terminal game: `python main.py` or the widget: `python widget.py`.
3. Optional: install `pytest` and run `pytest -q`.

## Code Style & Structure
- Keep logic in `game/` modules:
  - `engine.py` (GameSession, CLI loop)
  - `economy.py` (state, myth deck, tolerance, evaluation)
  - `scenarios.py` (data-only scenario definitions)
  - `ui.py` (text formatting; return strings)
  - `models.py` (dataclasses, type aliases)
- UI should **consume strings** from `ui.py` and **not** hardcode prints.
- Prefer small, focused functions and clear names.

## Adding a Myth Card
Edit `config.json` (preferred) or `game/economy.py` (fallback):
```json
{
  "myth_deck": [
    {"name": "Guild Dividend", "effect": {"savings": 8, "trust": 3}}
  ]
}
```
Cards must include a `name` and an `effect` map of variable → delta.

## Adding a Scenario
Edit `game/scenarios.py` and duplicate a `Scenario(...)` block. Keep `success_commands` as tuples like `("adjust trust", -15)`.

## Tests
- Add tests in `tests/`. Example patterns:
  - State changes after `draw_myth()`
  - Tolerance checks in `evaluate_outcome()`
- Run `pytest -q`.

## Commits & PRs
- Use clear commit messages: `feat: add myth card Guild Dividend`.
- Describe changes in PRs. Link to issues if any.

## Licensing
- MIT License. Please keep/edit headers where relevant.

## Community Norms
- Be kind, constructive, and curious.
- Prefer PRs with small, reviewable diffs.
