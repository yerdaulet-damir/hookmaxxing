#!/usr/bin/env python3
"""Flag clipped logic and common AI constructions in publishable copy."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


PATTERNS = {
    "clipped-contrast": r"[.!?]\s+(?:This|That|It|But)\s+(?:one\s+)?(?:doesn['’]t|isn['’]t|won['’]t|can['’]t)\s*[.!?]",
    "binary-reframe": r"\b(?:isn['’]t|is not|wasn['’]t|was not)\s+[^.!?]{1,55}[.!?]\s+(?:It|This|That)\s+(?:is|was)\b",
    "throat-clearing": r"\b(?:here['’]s the thing|let['’]s break this down|it['’]s worth noting|let that sink in)\b",
    "fake-question": r"(?:^|[.!?]\s+)(?:The result|The problem|The catch|The solution)\?",
    "generic-ai-claim": r"\b(?:game[- ]changer|unlock your|revolutionary|seamless|the real secret|the truth no one tells you)\b",
}


def lint(text: str) -> list[dict[str, object]]:
    findings: list[dict[str, object]] = []
    for rule, pattern in PATTERNS.items():
        for match in re.finditer(pattern, text, flags=re.I | re.M):
            findings.append({"rule": rule, "offset": match.start(), "excerpt": match.group(0).strip()})
    for match in re.finditer(r"[—–]", text):
        findings.append({"rule": "long-dash", "offset": match.start(), "excerpt": match.group(0)})

    sentences = [part.strip() for part in re.split(r"(?<=[.!?])\s+", text) if part.strip()]
    for index in range(len(sentences) - 2):
        stack = sentences[index : index + 3]
        if all(len(re.findall(r"\b\w+\b", sentence)) <= 6 for sentence in stack):
            excerpt = " ".join(stack)
            offset = text.find(stack[0])
            findings.append({"rule": "fragment-stack", "offset": offset, "excerpt": excerpt})
    return sorted(findings, key=lambda item: (int(item["offset"]), str(item["rule"])))


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("path", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    findings = lint(args.path.read_text(encoding="utf-8"))
    if args.json:
        print(json.dumps(findings, ensure_ascii=False, indent=2))
    elif findings:
        for item in findings:
            print(f"{item['rule']}: {item['excerpt']}")
    else:
        print("copy lint passed")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(main())
