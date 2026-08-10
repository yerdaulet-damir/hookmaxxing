# Hook bank protocol

A large hook bank is a research corpus. It is not a vending machine for
finished openings.

## Why use a corpus

One reference can tempt the writer to imitate a creator. Hundreds or thousands
of references make repeated mechanisms easier to see:

- where the viewer is called out;
- how long the setup takes;
- which words carry contrast, cause, and consequence;
- what kind of proof appears in the first frame;
- how the opening hands the viewer into the body;
- which structures have become category wallpaper.

The value is in comparison and retrieval. Volume alone does not make the hooks
good, true, current, or suitable for another niche.

## Local-first storage

Hookmaxxing ships a local bank tool:

```bash
python3 skills/write-scroll-stopping-hooks/scripts/hook_bank.py import hooks.csv
python3 skills/write-scroll-stopping-hooks/scripts/hook_bank.py stats
python3 skills/write-scroll-stopping-hooks/scripts/hook_bank.py search \
  "developer tutorial shared agent core" --limit 20
```

The default database is `~/.hookmaxxing/hooks.sqlite3`. It remains on the
machine and is not committed. The importer accepts line-based text or Markdown,
CSV, JSON, and JSONL. Use `--column hook` when a table uses an unusual field
name.

The database starts empty. Hookmaxxing does not bundle a 200-reel or 2,200-hook
corpus. Never describe the tool as having studied those records unless the
records are present, traceable, and audited.

### Current schema

The SQLite database stores one row per imported hook:

```sql
CREATE TABLE hooks (
    id INTEGER PRIMARY KEY,
    text TEXT NOT NULL,
    canonical TEXT NOT NULL UNIQUE,
    source TEXT NOT NULL
);
```

- `text` preserves the imported line.
- `canonical` lowercases it and removes punctuation for exact deduplication.
- `source` records the local input path so the line can be traced on that
  machine.

The current bank does not store video files, thumbnails, full transcripts,
creator identity, platform metrics, publish dates, hook labels, or causal
performance claims. Keep those in the source corpus when they matter; the bank
is a lightweight retrieval index, not a social analytics warehouse.

### Importing hook sheets from images

An image full of prompts is not ready for direct import.

1. Keep the original image local and record where it came from when known.
2. Run OCR to create a draft sidecar text file.
3. Compare every OCR line against the image; handwriting and punctuation often
   produce silent errors.
4. Remove headings, CTA slides, duplicate lines, and claims that are not hooks.
5. Store one corrected prompt per line and import the sidecar file.
6. Treat the imported lines as structural prompts with unknown performance, not
   as proven winners.

A CTA asking viewers to comment for more prompts belongs to distribution or
lead capture. Do not mix it into the hook corpus merely because it appears in
the same carousel.

Only import material the user owns or is allowed to analyze. Keep source names
so a retrieved line can be traced.

## Retrieval workflow

1. Write the central argument and receipt before searching.
2. Query with the viewer situation, content job, object, and mechanism.
3. Pull 10-30 references from different sources when possible.
4. Label what each reference is doing. Do not begin rewriting yet.
5. Cluster by mechanism, not superficial wording.
6. Note transitional grammar: contrast, cause, consequence, sequence, or
   qualification.
7. Draft from the user's facts without looking at the exact source sentence.
8. Compare the draft against retrieved lines for accidental copying.
9. Run the proof, payoff, ownability, and human-flow gates.

## Mechanism labels

Use one or more:

| Label | What to inspect |
|---|---|
| recognition | the lived scene that identifies the viewer |
| contrast | the concrete A/B gap and the word connecting it |
| curiosity | the missing mechanism or consequence |
| demonstration | what visible action proves the premise |
| result | what changed and under which condition |
| mistake | the behavior, cause, and cost |
| decision | the signal that tells the viewer what to do |
| story | where the opening enters the sequence |
| authority | the bounded experience, corpus, or source |
| utility | the reusable object promised to the viewer |

## Corpus quality checks

A bank can contain thousands of weak hooks. Sample and measure:

- duplicate and near-duplicate rate;
- share with an identifiable viewer situation;
- share with a visible or cited receipt;
- share that can be pasted into another niche unchanged;
- overused openings and phrase families;
- provenance coverage;
- date and platform coverage;
- proportion that depends on fabricated first-person authority;
- fragment and binary-reframe frequency.

Do not call a corpus "proven" unless performance data is attached and the
measurement is comparable. A line saved from a high-view video may not have
caused the views.

## Transformation distance

A safe adaptation changes the underlying material, not merely the nouns.

Weak adaptation:

```text
Source: I tested five cameras, and only one was worth it.
Draft: I tested five AI agents, and only one was worth it.
```

Structural study:

```text
Observed mechanism: bounded comparison + selection criterion + open reason
User truth: three clients share one agent core
Draft: Our terminal, Telegram bot, and desktop app look separate, but all three
run the same agent core. The architecture diagram shows where they split.
```

The second draft uses the user's actual system, names the mechanism, and carries
its own proof.

## Missing corpus behavior

If the user mentions a bank that cannot be located:

1. Search likely project, skill, download, desktop, cloud, and prior-session
   paths by filename and content.
2. Report what was searched and which nearby assets were found.
3. Do not claim the bank was integrated.
4. Leave the importer ready and state the supported formats.
5. Ask for the file only if the current task genuinely cannot proceed without
   its exact contents.

The rest of the skill still works without a corpus. The bank improves reference
coverage, but it does not replace audience research or proof.
