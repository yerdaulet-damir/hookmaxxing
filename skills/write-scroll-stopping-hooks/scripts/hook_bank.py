#!/usr/bin/env python3
"""Import and search a local hook corpus without third-party dependencies."""

from __future__ import annotations

import argparse
import csv
import json
import re
import sqlite3
from collections.abc import Iterable
from pathlib import Path


DEFAULT_DB = Path.home() / ".hookmaxxing" / "hooks.sqlite3"
TEXT_KEYS = ("hook", "text", "headline", "title", "opening", "copy")


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def canonical(text: str) -> str:
    return re.sub(r"[^a-z0-9]+", " ", normalize(text).casefold()).strip()


def usable(text: str) -> bool:
    words = re.findall(r"\w+", text, flags=re.UNICODE)
    return 3 <= len(words) <= 120 and not text.lstrip().startswith(("#", "```"))


def text_from_mapping(row: dict[object, object], column: str | None) -> str | None:
    if column and column in row:
        value = row[column]
        return value if isinstance(value, str) else None
    lowered = {str(key).casefold(): value for key, value in row.items()}
    for key in TEXT_KEYS:
        value = lowered.get(key)
        if isinstance(value, str):
            return value
    for value in row.values():
        if isinstance(value, str) and usable(value):
            return value
    return None


def rows_from_json(value: object, column: str | None) -> Iterable[str]:
    if isinstance(value, str):
        yield value
    elif isinstance(value, list):
        for item in value:
            yield from rows_from_json(item, column)
    elif isinstance(value, dict):
        text = text_from_mapping(value, column)
        if text:
            yield text
        else:
            for child in value.values():
                if isinstance(child, (list, dict)):
                    yield from rows_from_json(child, column)


def read_hooks(path: Path, column: str | None) -> Iterable[str]:
    suffix = path.suffix.casefold()
    if suffix == ".csv":
        with path.open(encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                text = text_from_mapping(row, column)
                if text:
                    yield text
        return
    if suffix == ".json":
        yield from rows_from_json(json.loads(path.read_text(encoding="utf-8")), column)
        return
    if suffix == ".jsonl":
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                yield from rows_from_json(json.loads(line), column)
        return
    for line in path.read_text(encoding="utf-8").splitlines():
        yield line


def connect(path: Path) -> sqlite3.Connection:
    path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(path)
    db.execute(
        """
        CREATE TABLE IF NOT EXISTS hooks (
            id INTEGER PRIMARY KEY,
            text TEXT NOT NULL,
            canonical TEXT NOT NULL UNIQUE,
            source TEXT NOT NULL
        )
        """
    )
    return db


def import_paths(db: sqlite3.Connection, paths: list[Path], column: str | None) -> tuple[int, int]:
    added = 0
    skipped = 0
    for path in paths:
        if not path.is_file():
            raise FileNotFoundError(path)
        for raw in read_hooks(path, column):
            text = normalize(raw)
            key = canonical(text)
            if not key or not usable(text):
                skipped += 1
                continue
            cursor = db.execute(
                "INSERT OR IGNORE INTO hooks(text, canonical, source) VALUES (?, ?, ?)",
                (text, key, str(path.resolve())),
            )
            if cursor.rowcount:
                added += 1
            else:
                skipped += 1
    db.commit()
    return added, skipped


def score(query: str, text: str) -> tuple[float, int]:
    query_key = canonical(query)
    text_key = canonical(text)
    terms = set(query_key.split())
    words = set(text_key.split())
    overlap = len(terms & words)
    coverage = overlap / max(1, len(terms))
    phrase_bonus = 1.0 if query_key and query_key in text_key else 0.0
    return coverage + phrase_bonus, overlap


def search(db: sqlite3.Connection, query: str, limit: int) -> list[dict[str, object]]:
    ranked = []
    for hook_id, text, source in db.execute("SELECT id, text, source FROM hooks"):
        value, overlap = score(query, text)
        if overlap:
            ranked.append((value, overlap, hook_id, text, source))
    ranked.sort(key=lambda item: (-item[0], -item[1], len(item[3]), item[2]))
    return [
        {"id": item[2], "text": item[3], "source": item[4], "score": round(item[0], 3)}
        for item in ranked[:limit]
    ]


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--db", type=Path, default=DEFAULT_DB)
    sub = parser.add_subparsers(dest="command", required=True)

    importer = sub.add_parser("import", help="Import hook files into the local bank")
    importer.add_argument("paths", nargs="+", type=Path)
    importer.add_argument("--column")

    finder = sub.add_parser("search", help="Search by audience, object, and mechanism")
    finder.add_argument("query")
    finder.add_argument("--limit", type=int, default=20)
    finder.add_argument("--json", action="store_true")

    sub.add_parser("stats", help="Show local bank size and source count")
    return parser


def main() -> int:
    args = build_parser().parse_args()
    db = connect(args.db)
    try:
        if args.command == "import":
            added, skipped = import_paths(db, args.paths, args.column)
            total = db.execute("SELECT COUNT(*) FROM hooks").fetchone()[0]
            print(f"added={added} skipped={skipped} total={total} db={args.db}")
        elif args.command == "stats":
            total = db.execute("SELECT COUNT(*) FROM hooks").fetchone()[0]
            sources = db.execute("SELECT COUNT(DISTINCT source) FROM hooks").fetchone()[0]
            print(f"hooks={total} sources={sources} db={args.db}")
        else:
            results = search(db, args.query, max(1, args.limit))
            if args.json:
                print(json.dumps(results, ensure_ascii=False, indent=2))
            else:
                for item in results:
                    print(f"[{item['id']}] {item['text']}\n    source={item['source']}")
    finally:
        db.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
