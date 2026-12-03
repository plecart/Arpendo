"""Les aides des tests de la pipeline (`.claude/tests/`), importées par `from conftest import …`."""

from pathlib import Path

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
"""La racine du dépôt : `.claude/tests/` est à deux niveaux sous elle."""
