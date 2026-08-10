# Reference Video Study Protocol

Use this protocol when a user asks Hermes to learn a creator's method from one
or more videos. The deliverable is reusable doctrine with evidence, not a recap.

## Contents

1. [Scope the claim](#scope-the-claim)
2. [Freeze the source package](#freeze-the-source-package)
3. [Inspect three evidence layers](#inspect-three-evidence-layers)
4. [Delegate without averaging](#delegate-without-averaging)
5. [Trace sublines](#trace-sublines)
6. [Build doctrine](#build-doctrine)
7. [Quality gate](#quality-gate)

## Scope the claim

Write what the source is supposed to teach before consuming it. Separate:

- subject matter (`hooks`, `editing`, `offers`);
- claimed method (`Rule of One`, `six archetypes`);
- desired capability (`write and diagnose stronger openings`);
- non-goal (`copy personality, slang, or unsupported success claims`).

## Freeze the source package

For each YouTube source, retain locally when permitted:

- canonical URL and video ID;
- metadata/info JSON;
- actual video at a reviewable resolution;
- captions in VTT or JSON3;
- audio transcription when captions are missing or unreliable;
- a labeled early/middle/late contact sheet;
- targeted frames for visual examples, diagrams, and on-screen checklists.

Use `yt-dlp` or the project's configured downloader. YouTube may require its
current JavaScript challenge solver and a supported browser-impersonation
backend. Treat a subtitle-only fetch as incomplete when the method depends on
visuals. Do not call a source “watched” if only a summary or transcript was read.

For local transcription, use the configured podcast-transcribe/faster-whisper
service when present. Specify the language/model explicitly. Preserve timestamps.

Do not commit downloaded copyrighted videos to the repository. Commit derived,
attributed notes and links.

## Inspect three evidence layers

### 1. Spoken argument

Extract:

- exact thesis;
- argument chain in timestamp order;
- definitions and named steps;
- worked examples;
- qualifications and contradictions;
- performance or causal claims that remain unverified.

### 2. Visual/delivery grammar

Inspect the actual video for:

- first frame and first five seconds;
- relationship between image, speech, text, and sound;
- when proof appears;
- on-screen frameworks/checklists;
- edit density, rhythm, gestures, framing, and demonstration;
- whether the source practices its own advice.

### 3. Operational behavior

Convert the source into decisions another agent can execute:

- inputs required;
- ordered steps;
- selection rules;
- rejection/kill rules;
- examples and counterexamples;
- verification checklist;
- what must never be inferred or fabricated.

Label every note as one of:

- **Source claim** — explicitly stated by the creator.
- **Observed** — visible/audible in the inspected media.
- **Inference** — derived implementation or interpretation.
- **Verified subline** — checked against the named original source.

## Delegate without averaging

When subagents are requested or useful, assign bounded source ownership. Give
each reviewer the local video, captions, metadata, and a consistent report
contract. Require timestamps and direct visual inspection.

Do not ask several agents for generic summaries and merge the most common
phrasing. Preserve disagreements, uncertainties, and source-specific mechanisms.
One agent may implement the synthesis, but a separate reviewer should
forward-test the resulting skill without being told the intended answer.

## Trace sublines

Follow a named reference only when it can change the playbook. Useful sublines:

- original book, paper, ad, framework, or creator being credited;
- a linked deeper lesson that defines a missing step;
- a worked example needed to verify the claimed mechanism;
- a measurement method needed to test the advice.

For every subline record:

```text
Reference: [canonical title/author/link]
Why it matters: [missing rule or evidence]
What it changes: [playbook decision]
Confidence: [verified / likely attribution / unresolved]
```

Avoid bibliography theater. A source list that changes no decisions is noise.
Prefer original/primary materials. Do not rely on unauthorized PDF mirrors when
a legitimate publisher, library, journal, creator site, or canonical video exists.

## Build doctrine

The reusable artifact should contain:

1. a compact workflow in `SKILL.md`;
2. detailed source studies with timestamps in `references/`;
3. reusable patterns/examples in a separate reference;
4. explicit anti-patterns and truth/evidence gates;
5. a measurable evaluation or forward test.

Keep source-specific slang and claims in the notes. Promote only behavior that
generalizes and whose boundaries are understood.

## Quality gate

- [ ] Canonical sources are identified.
- [ ] Actual video, captions, metadata, and frames were inspected.
- [ ] Claims, observations, inferences, and verified sublines are separated.
- [ ] Every promoted rule has a timestamped source or explicit derivation.
- [ ] Performance numbers are labeled as creator claims unless independently verified.
- [ ] The playbook contains selection and kill rules, not only tips.
- [ ] No personal experience, metric, quote, or case study was invented.
- [ ] Copyrighted source video/transcripts are not committed wholesale.
- [ ] A fresh agent can use the skill without seeing the intended answer.
- [ ] The forward test checks truth, specificity, proof, and payoff—not only style.
