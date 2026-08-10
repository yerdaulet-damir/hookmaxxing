"""Hermes plugin adapter for Hookmaxxing."""

from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parent
SKILL_DIR = ROOT / "skills" / "write-scroll-stopping-hooks"


def register(ctx: Any) -> None:
    """Register the bundled skill without adding tools or prompt hooks."""
    ctx.register_skill("write-scroll-stopping-hooks", SKILL_DIR / "SKILL.md")
