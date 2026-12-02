#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = [
#   "pymupdf>=1.24.0",
#   "python-docx>=1.1.0",
# ]
# ///
"""Cross-platform audit CLI for Indonesian CS/AI/Robotics academic writing.

Subcommands:
  scan       Scan .tex/.md/.docx/.pdf files against universal-lexicon.json,
             detect split English/Indonesian terminology, and check LaTeX
             front-matter consistency.
  highlight  Annotate a compiled PDF with color-coded highlights & popup notes.
  learn      Append or update a rule in universal-lexicon.json.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

import pymupdf


DEFAULT_LEXICON = Path(__file__).resolve().parent.parent / "references" / "universal-lexicon.json"

CATEGORY_COLORS = {
    "T": (1.0, 0.55, 0.40),   # Terminologi / Calque -> coral
    "I": (1.0, 0.92, 0.35),   # Inkonsistensi -> yellow
    "K": (0.65, 0.95, 0.65),  # Kebahasaan / EYD -> light green
    "F": (0.60, 0.85, 1.0),   # Fakta / Rujukan -> light blue
}

CATEGORY_TITLES = {
    "T": "Terminologi/Calque",
    "I": "Inkonsistensi",
    "K": "Kebahasaan/EYD",
    "F": "Fakta/Rujukan",
}


def load_lexicon(path: Path) -> dict:
    if not path.exists():
        print(f"Lexicon file not found: {path}", file=sys.stderr)
        sys.exit(1)
    return json.loads(path.read_text(encoding="utf-8"))


def write_json(data: object, out_path: Path) -> None:
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def extract_text_records(file_path: Path) -> list[tuple[str, str]]:
    """Return list of (location_label, plain_text) from .tex/.md/.docx/.pdf."""
    suf = file_path.suffix.lower()
    if suf in (".tex", ".md", ".txt"):
        lines = file_path.read_text(encoding="utf-8", errors="replace").splitlines()
        records: list[tuple[str, str]] = []
        for idx, line in enumerate(lines, 1):
            clean = line
            if suf == ".tex":
                clean = re.sub(r"(?<!\\)%.*", "", clean)
                clean = re.sub(r"\\(?:textit|textbf|texttt)\{([^}]*)\}", r"\1", clean)
            if clean.strip():
                records.append((f"{file_path.name}:L{idx}", clean))
        return records

    if suf == ".docx":
        import docx  # lazy import from script deps

        doc = docx.Document(str(file_path))
        records = []
        for idx, p in enumerate(doc.paragraphs, 1):
            if p.text.strip():
                records.append((f"{file_path.name}:P{idx}", p.text))
        for ti, tbl in enumerate(doc.tables, 1):
            for ri, row in enumerate(tbl.rows, 1):
                row_txt = " | ".join(c.text.strip() for c in row.cells if c.text.strip())
                if row_txt:
                    records.append((f"{file_path.name}:T{ti}R{ri}", row_txt))
        return records

    if suf == ".pdf":
        doc = pymupdf.open(str(file_path))
        return [(f"{file_path.name}:p{i + 1}", page.get_text()) for i, page in enumerate(doc)]

    print(f"Unsupported input extension: {file_path}", file=sys.stderr)
    sys.exit(1)


def check_latex_frontmatter(tex_files: list[Path]) -> dict:
    """Validate DAFTAR SINGKATAN and DAFTAR ISTILAH ordering and usage vs body."""
    main_tex = next((p for p in tex_files if p.name == "main.tex"), None)
    if main_tex is None:
        return {}

    main_src = main_tex.read_text(encoding="utf-8", errors="replace")
    body_parts = []
    for p in tex_files:
        if p.name != "main.tex" and p.suffix.lower() == ".tex":
            raw = p.read_text(encoding="utf-8", errors="replace")
            stripped = re.sub(r"(?<!\\)%.*", "", raw)
            stripped = re.sub(r"\\(?:textit|textbf|texttt)\{([^}]*)\}", r"\1", stripped)
            body_parts.append(stripped)
    if not body_parts:
        return {}
    body = "\n".join(body_parts)

    report: dict = {}

    m_sing = re.search(
        r"\\frontmattertitle\{DAFTAR SINGKATAN\}.*?\\endfoot(.*?)\\end\{xltabular\}",
        main_src,
        re.S,
    )
    if m_sing:
        rows = [r.strip() for r in m_sing.group(1).split(r"\\") if "&" in r]
        keys = [r.split("&", 1)[0].strip() for r in rows]
        items = [part.strip() for k in keys for part in k.split(",") if part.strip()]
        unused = [
            s
            for s in items
            if not re.search(rf"(?<![A-Za-z0-9]){re.escape(s)}(?![A-Za-z0-9])", body)
        ]
        report["daftar_singkatan"] = {
            "count": len(items),
            "alphabetical": keys == sorted(keys, key=lambda x: x.lower()),
            "unused_in_body": unused,
        }

    m_ist = re.search(
        r"\\frontmattertitle\{DAFTAR ISTILAH\}.*?\\endfoot(.*?)\\end\{xltabular\}",
        main_src,
        re.S,
    )
    if m_ist:
        rows = [r.strip() for r in m_ist.group(1).split(r"\\") if "&" in r]
        terms = []
        for r in rows:
            col1 = r.split("&", 1)[0].strip()
            plain = re.sub(
                r"\\textit\{([^}]*)\}|\\'([a-zA-Z])|\$([^$]*)\$",
                lambda m: m.group(1) or m.group(2) or m.group(3) or "",
                col1,
            ).strip()
            terms.append(plain)
        unused_terms = []
        body_low = body.lower()
        for t in terms:
            key = t.split("(")[0].strip().lower()
            if key and key not in body_low and key.replace(" ", "-") not in body_low:
                unused_terms.append(t)
        report["daftar_istilah"] = {
            "count": len(terms),
            "alphabetical": terms == sorted(terms, key=lambda x: x.lower()),
            "not_found_verbatim_in_body": unused_terms,
        }

    return report


def cmd_scan(args: argparse.Namespace) -> None:
    lexicon = load_lexicon(Path(args.lexicon))
    rules = lexicon.get("rules", [])
    input_paths = [Path(p) for p in args.inputs]
    for p in input_paths:
        if not p.exists():
            print(f"Input file not found: {p}", file=sys.stderr)
            sys.exit(1)

    all_records: list[tuple[str, str]] = []
    for p in input_paths:
        all_records.extend(extract_text_records(p))

    full_text_lower = "\n".join(txt.lower() for _, txt in all_records)
    findings: list[dict] = []
    split_warnings: list[dict] = []
    code_counters = {"T": 0, "I": 0, "K": 0, "F": 0}

    for rule in rules:
        cat = rule["category"]
        matched_variants: list[str] = []
        locations: list[str] = []

        for pat in rule["avoid_patterns"]:
            regex = re.compile(rf"(?<![A-Za-z0-9]){re.escape(pat)}(?![A-Za-z0-9])", re.IGNORECASE)
            for loc, txt in all_records:
                for m in regex.finditer(txt):
                    matched_variants.append(m.group(0))
                    if loc not in locations:
                        locations.append(loc)

        if matched_variants:
            code_counters[cat] = code_counters.get(cat, 0) + 1
            code = f"{cat}{code_counters[cat]}"
            findings.append(
                {
                    "code": code,
                    "rule_id": rule["id"],
                    "category": cat,
                    "phrase": rule["avoid_patterns"][0],
                    "variants": sorted(set(matched_variants), key=str.lower),
                    "suggestion": rule["preferred"],
                    "reason": rule["reason"],
                    "locations": locations[:20],
                    "occurrence_count": len(matched_variants),
                }
            )

            en_hits = [
                en
                for en in rule.get("pair_english", [])
                if re.search(rf"(?<![A-Za-z0-9]){re.escape(en)}(?![A-Za-z0-9])", full_text_lower)
            ]
            if en_hits:
                split_warnings.append(
                    {
                        "rule_id": rule["id"],
                        "indonesian_found": sorted(set(matched_variants), key=str.lower),
                        "english_found": en_hits,
                        "preferred": rule["preferred"],
                    }
                )

    frontmatter = check_latex_frontmatter([p for p in input_paths if p.suffix.lower() == ".tex"])
    report = {
        "scanned_files": [str(p) for p in input_paths],
        "findings_count": len(findings),
        "split_terminology_count": len(split_warnings),
        "findings": findings,
        "split_terminology": split_warnings,
        "frontmatter_checks": frontmatter,
    }
    write_json(report, Path(args.output))
    print(
        f"Scan complete: {len(findings)} rule hits, {len(split_warnings)} split-term warnings. "
        f"Report written to: {args.output}"
    )


def search_page_flexible(page: pymupdf.Page, phrase: str) -> list[pymupdf.Quad]:
    """Find phrase quads on PDF page, handling soft hyphenation line wraps."""
    quads = page.search_for(phrase, quads=True)
    if quads:
        return quads

    words = page.get_text("words")
    if not words:
        return []

    joined: list[str] = []
    idx_map: list[tuple[int, int]] = []
    i = 0
    while i < len(words):
        w = words[i][4]
        if w.endswith("-") and i + 1 < len(words) and words[i + 1][2] < words[i][0]:
            joined.append(w[:-1] + words[i + 1][4])
            idx_map.append((i, i + 1))
            i += 2
        else:
            joined.append(w)
            idx_map.append((i, i))
            i += 1

    p_toks = phrase.lower().split()
    m = len(p_toks)
    if m == 0:
        return []

    res: list[pymupdf.Quad] = []
    for k in range(len(joined) - m + 1):
        cand = [re.sub(r"[.,;:()]+$", "", x.lower()) for x in joined[k : k + m]]
        if cand == p_toks:
            line_rects: dict[float, pymupdf.Rect] = {}
            for j in range(k, k + m):
                a, b = idx_map[j]
                for wi in range(a, b + 1):
                    r = pymupdf.Rect(words[wi][:4])
                    key = round(r.y0, 0)
                    line_rects[key] = (line_rects[key] | r) if key in line_rects else r
            for r in line_rects.values():
                res.append(r.quad)
    return res


def cmd_highlight(args: argparse.Namespace) -> None:
    pdf_path = Path(args.pdf)
    findings_path = Path(args.findings)
    out_path = Path(args.output)

    if not pdf_path.exists():
        print(f"PDF not found: {pdf_path}", file=sys.stderr)
        sys.exit(1)
    if not findings_path.exists():
        print(f"Findings JSON not found: {findings_path}", file=sys.stderr)
        sys.exit(1)

    raw = json.loads(findings_path.read_text(encoding="utf-8"))
    items = raw["findings"] if isinstance(raw, dict) and "findings" in raw else raw
    if not isinstance(items, list):
        print("Findings JSON must be a list or contain a 'findings' list.", file=sys.stderr)
        sys.exit(1)

    doc = pymupdf.open(str(pdf_path))
    highlighted_total = 0
    per_code: list[dict] = []

    for item in items:
        cat = str(item.get("category", "T")).upper()[:1]
        color = CATEGORY_COLORS.get(cat, CATEGORY_COLORS["T"])
        title = CATEGORY_TITLES.get(cat, "Audit")
        code = item.get("code", cat)
        phrase = item.get("phrase", "")
        variants = list(dict.fromkeys([phrase] + list(item.get("variants", []))))
        variants = [v for v in variants if v and v.strip()]
        suggestion = item.get("suggestion", "")
        reason = item.get("reason", "")

        pages_hit: list[int] = []
        quads_hit = 0
        for pno in range(len(doc)):
            page = doc[pno]
            matched_rects: list[pymupdf.Rect] = []
            for var in variants:
                for q in search_page_flexible(page, var):
                    rect = q.rect if hasattr(q, "rect") else pymupdf.Rect(q)
                    if any(
                        rect.intersects(mr) and (rect & mr).get_area() > 0.7 * rect.get_area()
                        for mr in matched_rects
                    ):
                        continue
                    annot = page.add_highlight_annot(q)
                    annot.set_colors(stroke=color)
                    note_lines = [f"[{code}] {var}"]
                    if suggestion:
                        note_lines.append(f"-> {suggestion}")
                    if reason:
                        note_lines.append(reason)
                    annot.set_info(title=f"{code} ({title})", content="\n".join(note_lines))
                    annot.update()
                    matched_rects.append(rect)
                    pages_hit.append(pno + 1)
                    quads_hit += 1

        highlighted_total += quads_hit
        per_code.append({"code": code, "phrase": phrase, "quads": quads_hit, "pdf_pages": sorted(set(pages_hit))})

    out_path.parent.mkdir(parents=True, exist_ok=True)
    doc.save(str(out_path), garbage=4, deflate=True)
    if args.summary_json:
        write_json(
            {"pdf_output": str(out_path), "total_highlights": highlighted_total, "details": per_code},
            Path(args.summary_json),
        )
    print(f"Highlighted PDF saved to: {out_path} ({highlighted_total} highlight quads across {len(items)} items)")


def cmd_learn(args: argparse.Namespace) -> None:
    lex_path = Path(args.lexicon)
    lexicon = load_lexicon(lex_path)
    rules: list[dict] = lexicon.setdefault("rules", [])

    existing = next((r for r in rules if r["id"] == args.id), None)
    avoid_new = [a.strip().lower() for a in args.avoid if a.strip()]
    pair_new = [p.strip().lower() for p in (args.pair_english or []) if p.strip()]

    if existing:
        for a in avoid_new:
            if a not in existing["avoid_patterns"]:
                existing["avoid_patterns"].append(a)
        for p in pair_new:
            if p not in existing.setdefault("pair_english", []):
                existing["pair_english"].append(p)
        if args.preferred:
            existing["preferred"] = args.preferred
        if args.reason:
            existing["reason"] = args.reason
        action = "updated"
        entry = existing
    else:
        entry = {
            "id": args.id,
            "category": args.category.upper(),
            "avoid_patterns": avoid_new,
            "preferred": args.preferred,
            "pair_english": pair_new,
            "reason": args.reason,
        }
        rules.append(entry)
        action = "added"

    write_json(lexicon, lex_path)
    result = {"action": action, "lexicon": str(lex_path), "rule": entry, "total_rules": len(rules)}
    if args.output:
        write_json(result, Path(args.output))
    print(f"Lexicon {action}: '{args.id}' (total rules: {len(rules)})")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Indonesian Academic Style & Audit CLI")
    sub = parser.add_subparsers(dest="command", required=True)

    p_scan = sub.add_parser("scan", help="Scan documents against lexicon and check consistency")
    p_scan.add_argument("--inputs", nargs="+", required=True, help="Input .tex/.md/.docx/.pdf files")
    p_scan.add_argument("--lexicon", default=str(DEFAULT_LEXICON), help="Path to universal-lexicon.json")
    p_scan.add_argument("--output", required=True, help="Output JSON report path")

    p_hl = sub.add_parser("highlight", help="Highlight audited phrases in a PDF file")
    p_hl.add_argument("--pdf", required=True, help="Source PDF path")
    p_hl.add_argument("--findings", required=True, help="Findings JSON path (scan output or merged list)")
    p_hl.add_argument("--output", required=True, help="Highlighted PDF output path")
    p_hl.add_argument("--summary-json", default="", help="Optional summary JSON output path")

    p_learn = sub.add_parser("learn", help="Add or update a term rule in universal-lexicon.json")
    p_learn.add_argument("--lexicon", default=str(DEFAULT_LEXICON), help="Path to universal-lexicon.json")
    p_learn.add_argument("--id", required=True, help="Kebab-case rule ID")
    p_learn.add_argument("--category", choices=["T", "I", "K", "F"], required=True, help="Revision code category")
    p_learn.add_argument("--avoid", nargs="+", required=True, help="Phrase(s) to flag/avoid")
    p_learn.add_argument("--preferred", required=True, help="Recommended replacement")
    p_learn.add_argument("--pair-english", nargs="*", default=[], help="English twin terms for split-term check")
    p_learn.add_argument("--reason", required=True, help="Short rationale")
    p_learn.add_argument("--output", default="", help="Optional output JSON result path")

    return parser


def main() -> None:
    args = build_parser().parse_args()
    if args.command == "scan":
        cmd_scan(args)
    elif args.command == "highlight":
        cmd_highlight(args)
    elif args.command == "learn":
        cmd_learn(args)


if __name__ == "__main__":
    main()
