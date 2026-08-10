#!/usr/bin/env python3
"""Validate the portable Hookmaxxing package with no third-party dependencies."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "write-scroll-stopping-hooks"
REQUIRED = (
    ROOT / "README.md",
    ROOT / "LICENSE",
    ROOT / "assets" / "hookmaxxer.png",
    ROOT / "assets" / "logo.svg",
    ROOT / "plugin.yaml",
    ROOT / "__init__.py",
    ROOT / ".codex-plugin" / "plugin.json",
    ROOT / ".claude-plugin" / "plugin.json",
    ROOT / ".claude-plugin" / "marketplace.json",
    ROOT / ".agents" / "plugins" / "marketplace.json",
    SKILL / "SKILL.md",
    SKILL / "agents" / "openai.yaml",
    SKILL / "scripts" / "hook_bank.py",
    SKILL / "scripts" / "lint_copy.py",
    SKILL / "references" / "hook-bank-protocol.md",
    SKILL / "references" / "human-flow-and-anti-slop.md",
    SKILL / "references" / "pattern-library.md",
    SKILL / "references" / "source-studies.md",
    SKILL / "references" / "video-study-protocol.md",
)


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


for path in REQUIRED:
    if not path.is_file():
        fail(f"missing required file: {path.relative_to(ROOT)}")

for path in ROOT.rglob("*.json"):
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        fail(f"invalid JSON in {path.relative_to(ROOT)}: {exc}")

skill_text = (SKILL / "SKILL.md").read_text(encoding="utf-8")
frontmatter = re.match(r"\A---\n(.*?)\n---\n", skill_text, re.DOTALL)
if not frontmatter:
    fail("SKILL.md needs YAML frontmatter")

header = frontmatter.group(1)
for expected in (
    "name: write-scroll-stopping-hooks",
    "version: 1.1.0",
    "license: MIT",
):
    if expected not in header:
        fail(f"SKILL.md frontmatter missing {expected!r}")

link_pattern = re.compile(r"!?\[[^]]*]\(([^)]+)\)")
for markdown in ROOT.rglob("*.md"):
    text = markdown.read_text(encoding="utf-8")
    for raw_target in link_pattern.findall(text):
        target = raw_target.split("#", 1)[0].strip()
        if not target or "://" in target or target.startswith("mailto:"):
            continue
        resolved = (markdown.parent / target).resolve()
        if not resolved.exists():
            fail(
                f"broken local link in {markdown.relative_to(ROOT)}: {raw_target}"
            )

plugin_text = (ROOT / "plugin.yaml").read_text(encoding="utf-8")
for expected in ("name: hookmaxxing", "- write-scroll-stopping-hooks"):
    if expected not in plugin_text:
        fail(f"plugin.yaml missing {expected!r}")

print(f"OK: {len(REQUIRED)} required files, JSON, frontmatter, and links")
