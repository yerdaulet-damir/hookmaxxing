from __future__ import annotations

import importlib.util
import sqlite3
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "write-scroll-stopping-hooks" / "scripts"


def load(name: str):
    spec = importlib.util.spec_from_file_location(name, SCRIPTS / f"{name}.py")
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


class HookBankTests(unittest.TestCase):
    def test_import_deduplicates_and_searches(self) -> None:
        bank = load("hook_bank")
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source = root / "hooks.csv"
            source.write_text(
                "hook,niche\n"
                '"Your terminal and bot duplicate the same agent core",dev\n'
                '"A full calendar but an empty camera roll",marketing\n'
                '"Your terminal and bot duplicate the same agent core",dev\n',
                encoding="utf-8",
            )
            db = sqlite3.connect(root / "bank.sqlite3")
            db.execute(
                "CREATE TABLE hooks (id INTEGER PRIMARY KEY, text TEXT NOT NULL, "
                "canonical TEXT NOT NULL UNIQUE, source TEXT NOT NULL)"
            )
            added, skipped = bank.import_paths(db, [source], None)
            self.assertEqual((added, skipped), (2, 1))
            results = bank.search(db, "developer terminal bot agent core", 5)
            self.assertEqual(len(results), 1)
            self.assertIn("terminal and bot", results[0]["text"])
            db.close()


class CopyLintTests(unittest.TestCase):
    def test_flags_clipped_contrast(self) -> None:
        linter = load("lint_copy")
        bad = "Your terminal and bot duplicate the same brain. This one doesn't."
        self.assertIn("clipped-contrast", {item["rule"] for item in linter.lint(bad)})

    def test_accepts_connected_contrast(self) -> None:
        linter = load("lint_copy")
        good = (
            "Your terminal and bot probably duplicate the same brain, but Hermes "
            "uses one shared core for both."
        )
        self.assertEqual(linter.lint(good), [])


if __name__ == "__main__":
    unittest.main()
