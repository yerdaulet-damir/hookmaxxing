<p align="center">
  <img src="assets/hookmaxxer.png" width="220" alt="Hookmaxxer, the sharp-jawed hook-writing mascot">
</p>

<h1 align="center">Hookmaxxing</h1>

<p align="center"><em>Makes your AI agent disgustingly good at hooks.</em></p>

<p align="center">
  <img src="https://img.shields.io/badge/skill-Agent%20Skills-171717?style=flat-square" alt="Agent Skills">
  <img src="https://img.shields.io/badge/works%20with-Codex%20%7C%20Claude%20%7C%20Hermes-171717?style=flat-square" alt="Works with Codex, Claude, and Hermes">
  <img src="https://img.shields.io/badge/claims-invented%3A%200-171717?style=flat-square" alt="No invented claims">
  <img src="https://img.shields.io/badge/license-MIT-171717?style=flat-square" alt="MIT license">
</p>

---

You know the post.

> 5 game-changing tips to unlock your content potential

Nobody is angry at it. Nobody remembers it either.

The marketing guy asks for more punch. The dev changes three adjectives. The
agent returns 40 versions of the same beige sentence. Bruh.

Hookmaxxing gives the agent a stricter job: find one viewer, make one argument,
show the contrast, bring a receipt, and rewrite until the opening earns the
next second.

It was built by watching the videos, reading the frames, checking the examples,
and separating what the creators actually taught from what could be safely
derived. The result is a working playbook, not a bag of "viral hook" templates.

## Before / after

### Marketing

```text
Before
5 ways to improve your content strategy

After
Your content calendar is full, but your camera roll is empty. Start here.
```

The second line recognizes a situation, and `but` makes the gap audible. A
creator can prove it by showing the calendar beside the empty camera roll.

### Developer content

```text
Before
How to build better AI agents

After
Your Telegram bot and terminal agent probably duplicate the same brain,
but Hermes uses one shared core for both.
```

That hook only survives if the body shows the shared core, so Hookmaxxing asks
for the architecture diagram instead of inventing proof.

## The doctrine

```text
one viewer
+ one argument
+ truthful contrast
+ visible proof
+ many rewrites
```

Every publishable hook passes five gates:

1. One central argument.
2. One recognizable viewer in a real situation.
3. One legible contrast between state A and state B.
4. One receipt: result, object, quote, graph, screenshot, demo, or sourced fact.
5. A body that pays off the exact promise.

Missing receipt? The skill says so. It can lower the claim or propose a test. It
will not manufacture a customer quote, benchmark, personal story, or suspiciously
perfect percentage.

## What it does

- Writes hooks, titles, headlines, opening lines, subject lines, hero copy, ads,
  and short-form video openings.
- Diagnoses why an opening feels generic, divided, unbelievable, or impossible
  to show.
- Generates candidates across six evidence-aware archetypes, then curates the
  strongest few.
- Plans the first frame before polishing spoken copy.
- Scores finalists without averaging away fatal problems such as no proof or a
  dishonest payoff.
- Studies another niche video using a repeatable transcript plus visual protocol.
- Can search a user-provided private hook bank after it has been imported,
  without committing the corpus or treating retrieved lines as finished copy.
- Audits the connective tissue between thoughts, including `but`, `because`,
  `so`, `while`, and `then`, so compression does not turn into clipped AI copy.

The full operating manual lives in
[`skills/write-scroll-stopping-hooks/SKILL.md`](skills/write-scroll-stopping-hooks/SKILL.md).

## Install

### Codex

```bash
codex plugin marketplace add yerdaulet-damir/hookmaxxing
codex plugin add hookmaxxing@hookmaxxing
```

Restart Codex, then ask:

```text
Use $write-scroll-stopping-hooks to rewrite the opening of this dev tutorial.
```

### Claude Code

Send these as two separate commands:

```text
/plugin marketplace add yerdaulet-damir/hookmaxxing
```

```text
/plugin install hookmaxxing@hookmaxxing
```

Then ask Claude to use `write-scroll-stopping-hooks`.

### Hermes Agent

```bash
hermes plugins install yerdaulet-damir/hookmaxxing --enable
```

Restart Hermes. The plugin registers the bundled skill and leaves the core tool
surface alone.

### Any Agent Skills-compatible host

Clone the repo and copy this directory into the host's skills folder:

```text
skills/write-scroll-stopping-hooks/
```

The folder is self-contained. Keep its `references/` directory beside
`SKILL.md`.

## What is actually inside the skill

The skill is not one giant prompt. It uses progressive disclosure, so the agent
loads the operating procedure first and opens specialist references only when
the task needs them.

| File | What it contains | When the agent uses it |
|---|---|---|
| [`SKILL.md`](skills/write-scroll-stopping-hooks/SKILL.md) | The master workflow: body truth, audience language, contrast, visual proof, candidate generation, scoring, argument tree, measurement, and output format. | Every hook-writing or hook-diagnosis task. |
| [`pattern-library.md`](skills/write-scroll-stopping-hooks/references/pattern-library.md) | Six contrast archetypes, evidence-first openings, recognition and teaching structures, multimodal sequences, rewrites, and failure modes. | When generating or diagnosing hook structures. |
| [`source-studies.md`](skills/write-scroll-stopping-hooks/references/source-studies.md) | Timestamped studies of the seed reel, Hormozi, Mino Lee, Kallaway, Harry Dry, and the additional local short-form pack. Creator claims, direct observations, and our inferences are labeled separately. | When provenance or the reasoning behind a rule matters. |
| [`human-flow-and-anti-slop.md`](skills/write-scroll-stopping-hooks/references/human-flow-and-anti-slop.md) | Natural transitions, causal chains, fragment tests, spoken rhythm, fake contrasts, abstract AI language, and the final human-flow check. | Before delivering publishable copy. |
| [`hook-bank-protocol.md`](skills/write-scroll-stopping-hooks/references/hook-bank-protocol.md) | How to import, sample, label, retrieve, transform, and audit a large private corpus without copying it. | Only when a hook corpus is available. |
| [`video-study-protocol.md`](skills/write-scroll-stopping-hooks/references/video-study-protocol.md) | How to preserve a source, inspect transcript plus frames, follow sub-lines, separate evidence from inference, and add a new lesson. | When studying another video. |
| [`hook_bank.py`](skills/write-scroll-stopping-hooks/scripts/hook_bank.py) | Local SQLite import, deduplication, statistics, and keyword retrieval. | When the agent needs a large local bank. |
| [`lint_copy.py`](skills/write-scroll-stopping-hooks/scripts/lint_copy.py) | Deterministic warnings for clipped logic, fragment stacks, binary reframes, long dashes, and generic AI filler. | During the final copy pass. |
| [`openai.yaml`](skills/write-scroll-stopping-hooks/agents/openai.yaml) | The display name, short description, and default invocation shown by Codex. | Skill discovery and UI only. |

The package also contains plugin manifests for Codex, Claude, Hermes, and Agent
Skills-compatible hosts. Those files install the same skill; they do not contain
a second copywriting brain.

## Reference inventory

The public evidence set currently contains four full source studies:

| Source | What was extracted |
|---|---|
| [Alex Hormozi, Rule of One](https://www.youtube.com/watch?v=OyGKFhTf0go) | One central argument; every bullet, story, and fact must reinforce it. |
| [Mino Lee, Copy / Understand / Maximize](https://www.youtube.com/watch?v=SVikuuB2vkU) | Reference-bank construction, mechanism annotation, one-viewer language, and the seven-part rewrite checklist. |
| [Kallaway, six hook archetypes](https://www.youtube.com/watch?v=xnOe8aA9Pmw) | Contrast families, visual-first construction, and visual / spoken / text / sound alignment. |
| [Harry Dry on How I Write](https://www.youtube.com/watch?v=TUMjnmfsPeM) | Concrete, falsifiable, ownable copy; facts, conflict, structure, and cutting. |

The original `disgustinglygood.mp4` seed reel told us which four lines to
investigate. A separate local pack of 11 short-form videos added lessons about
immediate text hooks, mid-story entry, iteration, format families, ordinary
transition words, and why a hook bank should teach mechanisms instead of
supplying copy-paste lines. Four additional image sheets contributed roughly 80
template prompts across instant attention, storytelling, utility, and beginner
education; a fifth image was a comment-gated CTA, not a hook reference. The
repository contains derived notes, timestamps, and source links where available.
It does not publish downloaded videos, full transcripts, or unlicensed source
images.

### Is there a 200-reel or 2,200-hook database bundled here?

No. We could not locate that corpus, so the public repository does not pretend
to contain it. The bundled database starts empty and exists only after the user
imports a file they own or are allowed to analyze.

Current reference coverage is therefore:

```text
1 seed reel
+ 4 full public source studies
+ 11 local short-form videos represented by derived notes
+ 4 local hook-template sheets represented by derived mechanisms
+ 6 reusable contrast archetypes
+ 0 bundled rows in the private hook database
```

That distinction matters. A claim such as "studied 200 reels" should appear
only after 200 traceable source records have actually been imported and audited.

## Use a private hook bank

If you have a CSV, JSON, JSONL, Markdown, or line-based text collection, import
it into the local bank:

```bash
python3 skills/write-scroll-stopping-hooks/scripts/hook_bank.py import hooks.csv
python3 skills/write-scroll-stopping-hooks/scripts/hook_bank.py stats
python3 skills/write-scroll-stopping-hooks/scripts/hook_bank.py search \
  "developer tutorial shared agent core" --limit 20
```

The default database lives at `~/.hookmaxxing/hooks.sqlite3`. It is created on
first use and is not part of this GitHub repository. Each imported hook becomes
one row:

| Column | Meaning |
|---|---|
| `id` | Local numeric identifier. |
| `text` | Exact imported hook text. |
| `canonical` | Lowercased, punctuation-free form used for deduplication. |
| `source` | Absolute path of the imported source file, kept locally. |

The tool accepts CSV, JSON, JSONL, Markdown, or line-based text. It recognizes
fields named `hook`, `text`, `headline`, `title`, `opening`, or `copy`; use
`--column` for another name. It currently stores hook text and file provenance,
not video binaries, thumbnails, transcripts, creator metrics, or a claim that
the hook caused a video's performance.

Retrieved hooks are references for studying audience callouts, contrast, proof,
and sentence flow. The skill then closes the source wording and drafts from the
user's facts instead of swapping a few nouns into the retrieved line.

Run the copy linter on a draft:

```bash
python3 skills/write-scroll-stopping-hooks/scripts/lint_copy.py draft.txt
```

It flags clipped contrasts such as `This one doesn't.`, fragment stacks,
repeated binary reframes, long dashes, and common AI filler. A warning still
needs human judgment.

## Use it

Give the agent real material, even if it is rough:

```text
Use $write-scroll-stopping-hooks.

Audience: backend developers shipping their first agent
Body: the same agent core serves our CLI, Telegram gateway, and desktop app
Proof: architecture diagram and three running clients
Format: 45-second vertical video
Need: spoken hook, first-frame plan, and 3 alternatives
```

For diagnosis:

```text
Use $write-scroll-stopping-hooks to tell me the single biggest problem with
this opening, then rewrite it. Do not invent proof.
```

For a new niche reference:

```text
Study this video with the skill's video-study protocol. Inspect the visuals and
subtitles, identify the repeatable method, label inference clearly, and propose
a source-study patch. Do not imitate the creator's personality.
```

## Package tree

```text
skills/write-scroll-stopping-hooks/
├── SKILL.md                         complete operating workflow
├── agents/openai.yaml               Codex-facing metadata
├── scripts/
│   ├── hook_bank.py                  local corpus import and retrieval
│   └── lint_copy.py                  clipped-logic and AI-pattern lint
└── references/
    ├── hook-bank-protocol.md         safe retrieval from large corpora
    ├── human-flow-and-anti-slop.md   transitions, rhythm, and AI tells
    ├── pattern-library.md           archetypes, templates, failure modes
    ├── source-studies.md            timestamped source analysis
    └── video-study-protocol.md      how to learn from the next video
```

See the [timestamped notes](skills/write-scroll-stopping-hooks/references/source-studies.md)
for the exact boundary between creator claims, direct observation, and derived
workflow.

## The anti-slop clause

Hookmaxxing does not promise virality. It cannot rescue a video with no idea,
make an unsupported result true, or turn a niche label into audience research.

It does catch the familiar mess:

- five unrelated ideas fighting for the first sentence;
- "founders" or "AI" pretending to be a specific audience;
- fake secrets with no artifact behind them;
- contrarian theatre written only to annoy people;
- abstract captions floating over footage that proves nothing;
- 50 interchangeable outputs dumped on the user as "options."

## Teach it another video

The protocol is deliberately strict:

1. Preserve the source URL and obtain captions or a transcript.
2. Inspect the actual video at regular and event-based timestamps.
3. Separate spoken claims, visible evidence, and inference.
4. Follow named sources and sub-lines when they materially affect the method.
5. Extract a workflow only after the source boundaries are clear.
6. Add the lesson with timestamped evidence and anti-patterns.

Do not commit downloaded videos, full transcripts, or copyrighted source
material. Commit derived notes and links.

## Validate

```bash
python3 scripts/validate.py
```

The validator checks manifests, skill frontmatter, required files, and local
Markdown links using only the Python standard library.

## Contributing

Bring one of these:

- a concrete hook failure the current method misses;
- a source video with timestamped spoken and visual evidence;
- a better example with the receipt attached;
- a portability fix for an agent host.

Do not submit a list of generic templates with the niche nouns swapped. That is
the exact disease this repo exists to treat.

## License

[MIT](LICENSE). Use it, remix it, make the opening disgusting.
