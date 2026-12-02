---
name: scientific-id-style
description: >-
  Enforces consistent Indonesian academic writing style, anti-calque CS/AI/Robotics
  terminology, EYD typography, two-pass semantic and deterministic auditing with
  highlighted PDF output and revision codes, and a self-updating lexicon across
  reports, proposals, theses, and scientific papers.
---

# Scientific Indonesian Style & Two-Pass Audit

## Overview

Use this skill when drafting, rewriting, reviewing, or auditing Indonesian
academic documents (reports, capstone/thesis proposals, theses, papers) in
**Computer Science, AI/ML, Control Systems, and Robotics**. It combines three
capabilities:

1. **Drafting Guard:** Write natural, publication-grade Indonesian without raw
   English-to-Indonesian calques or mixed terminology.
2. **Two-Pass Zero-Miss Audit + Highlighted PDF:** Pair a deterministic Python
   scan (`scripts/doc_audit.py`) with a fresh-context semantic sweep (`research`
   subagent) to catch even unseen awkward translations, emitting coded review
   items (`T`, `I`, `K`, `F`) and a color-highlighted PDF copy.
3. **Self-Updating Lexicon (`learn`):** Persist newly discovered awkward terms or
   user vocabulary decisions into `references/universal-lexicon.json` so future
   projects never repeat the same mistake.

Always read [style-constitution.md](./references/style-constitution.md) before
major drafting or auditing, and inspect a project-local glossary (e.g.,
`.agents/project-glossary.md`) if present.

## Cross-Platform Setup

All scripts use PEP 723 inline dependencies and run identically on **Windows**
and **Linux** via `uv run` (never use bare `python` or OS-specific shell syntax).

## Mode 1: Drafting & Rewriting

1. Read [style-constitution.md](./references/style-constitution.md) and check
   [universal-lexicon.json](./references/universal-lexicon.json).
2. Keep metrics, algorithms, ML paradigms, optimization/loss terms, and tech
   stack/ROS/PyTorch terms in natural English (`\textit{...}` in LaTeX,
   *italic* in Markdown/Word) unless an established Indonesian convention applies.
3. Apply first-occurrence glossing (`tanpa peta (map-free)`,
   `dinamika maju (forward dynamics)`, `akumulasi galat (drift)`,
   `kebijakan (policy)`) only on first use, then use the short form strictly.
4. Keep numbers, units, and front matter (`DAFTAR SINGKATAN`, `DAFTAR ISTILAH`,
   figure/table captions, diagram labels) 100% synchronized.

## Mode 2: Two-Pass Zero-Miss Audit + Highlighted PDF

Follow [review-protocol.md](./references/review-protocol.md) strictly so nothing
slips past confirmation bias:

### Step 1 — Pass A (Deterministic Scan)

Run `doc_audit.py scan` to check lexicon matches, split terminology (English
vs Indonesian coexisting in the same corpus), and LaTeX front-matter
abbreviations/glossary hygiene:

```bash
uv run <skill_dir>/scripts/doc_audit.py scan \
  --inputs path/to/main.tex path/to/bab1.tex path/to/bab2.tex \
  --output /tmp/audit_scan.json
```

(On Windows, write output to the conversation scratch/temp folder rather than
polluting the project repo; read only the summary and relevant entries.)

### Step 2 — Pass B (Fresh-Context Semantic Sweep)

Do **not** rely solely on the static lexicon! Launch a clean `research` subagent
per chapter/section (so it has no authoring confirmation bias) with the prompt
template in [review-protocol.md](./references/review-protocol.md). Ask it to:

- Inspect sentence by sentence for **previously unseen** Indonesian noun,
  adjective, or verb phrases that sound like raw literal translations of CS,
  AI/ML, Control, Math, or Statistics English terms (such as *jarak sudut*,
  *secara terdiferensiasi*, *model penilai*).
- Flag EYD, unit/decimal spacing, and structural/factual gaps (`F`).

### Step 3 — Highlighted PDF & Coded Report

1. Merge Pass A + Pass B findings into a findings JSON file (format documented
   in [review-protocol.md](./references/review-protocol.md)).
2. If a compiled `.pdf` exists (or after compiling `.tex` if asked), run:

```bash
uv run <skill_dir>/scripts/doc_audit.py highlight \
  --pdf path/to/main.pdf \
  --findings path/to/findings.json \
  --output path/to/doc_Audit_Highlighted.pdf
```

   - **Fallback when no PDF exists:** Skip `highlight` cleanly, run Pass A + Pass B
     on `.tex`/`.md`/`.docx`, and inform the user that PDF highlighting is ready
     once compiled.
3. Present findings in chat grouped by compact codes (`T1..`, `I1..`, `K1..`,
   `F1..`) with exact locations, why it is awkward/ambiguous, and a clear
   recommendation so the user can reply by code (e.g., `"T1-T3 revisi, K2 biarkan"`).

## Mode 3: Self-Updating Lexicon (`learn`)

Whenever the user approves new terminology replacements from Pass B or catches a
new awkward phrase manually during a review:

1. Distinguish **project-specific terms** (put in workspace `.agents/project-glossary.md`)
   from **universal CS/AI/Robotics terms** (belong in `universal-lexicon.json`).
2. Offer to record universal terms using `doc_audit.py learn`:

```bash
uv run <skill_dir>/scripts/doc_audit.py learn \
  --id cosine-similarity \
  --category T \
  --avoid "kemiripan kosinus" \
  --preferred "cosine similarity (italic)" \
  --pair-english "cosine similarity" \
  --reason "Metrik vektor standar ML/aljabar linear tidak lazim diterjemahkan literal" \
  --output path/to/learn_result.json
```

3. Remind the user to commit and push inside the plugin repo
   (`~/agy-plugins/scientific-id-pack`) so Windows and Linux laptops stay synced.

## Common Mistakes

- **Checklist-only auditing:** Skipping Pass B (`research` subagent semantic
  sweep) lets new unseen calques pass undetected. Always run both passes.
- **Over-translating or over-italicizing:** Do not replace valid Indonesian
  connectors or user-locked terms (`kalang kendali PID`, `kalang tertutup`,
  `lapisan pengaman`, `tanpa peta`). Follow [style-constitution.md](./references/style-constitution.md).
- **Polluting the user's paper repository:** Keep temporary JSON reports in scratch
  or `/tmp`, and only place the highlighted PDF copy where requested.
