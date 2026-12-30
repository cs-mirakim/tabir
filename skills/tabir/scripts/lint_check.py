#!/usr/bin/env python3
"""Deterministic lint checker for Tabir rewritten text.

Zero external dependencies (Python 3 stdlib only).
Checks hard Stage 1 violations:
  - Banned punctuation (em/en dashes, double hyphens, prose semicolons with
    automatic exemption for standard multi-source academic parenthetical citations
    such as "(Warren et al., 2008; Zhou et al., 2021)")
  - Curly/smart quotes
  - Invisible Unicode / non-ASCII space characters
  - AI citation / tracking artifacts
  - Tier 1 banned AI vocabulary & roundabout copulas
  - Mechanical sentence openers
  - Structural/rhetorical AI clichés (trailing -ing puffery, binary contrasts,
    throat-clearing openers & fake-profound endings)

Reports warnings for:
  - Heuristic Oxford (serial) comma patterns
  - Low sentence-length burstiness (std dev < 3.5 across 4+ sentences)

Usage:
    python lint_check.py path/to/file.txt
    cat file.txt | python lint_check.py
    python lint_check.py path/to/file.txt --json

Exit codes:
    0 -> Zero hard violations (warnings may still be present)
    1 -> One or more hard violations found
    2 -> Input / CLI error
"""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path
from typing import Any

INVISIBLE_CHARS: dict[str, str] = {
    "\u200b": "ZERO WIDTH SPACE (U+200B)",
    "\u200c": "ZERO WIDTH NON-JOINER (U+200C)",
    "\u200d": "ZERO WIDTH JOINER (U+200D)",
    "\ufeff": "BOM / ZERO WIDTH NO-BREAK SPACE (U+FEFF)",
    "\u2060": "WORD JOINER (U+2060)",
    "\u2009": "THIN SPACE (U+2009)",
    "\u202f": "NARROW NO-BREAK SPACE (U+202F)",
    "\u00a0": "NON-BREAKING SPACE (U+00A0)",
}

CURLY_QUOTES: dict[str, str] = {
    "\u201c": "LEFT DOUBLE CURLY QUOTE",
    "\u201d": "RIGHT DOUBLE CURLY QUOTE",
    "\u2018": "LEFT SINGLE CURLY QUOTE",
    "\u2019": "RIGHT SINGLE CURLY QUOTE",
}

BANNED_WORDS: list[str] = [
    "delve",
    "delves",
    "delved",
    "delving",
    "deep dive",
    "tapestry",
    "testament",
    "underscore",
    "underscores",
    "underscored",
    "underscoring",
    "pivotal",
    "crucial",
    "vital",
    "vibrant",
    "intricate",
    "intricacies",
    "meticulous",
    "meticulously",
    "bolster",
    "bolsters",
    "bolstered",
    "bolstering",
    "garner",
    "garners",
    "garnered",
    "garnering",
    "interplay",
    "multifaceted",
    "nuanced",
    "foster",
    "fosters",
    "fostered",
    "fostering",
    "leverage",
    "leverages",
    "leveraged",
    "leveraging",
    "boasts",
    "landscape",
    "enduring",
    "indelible mark",
    "align with",
    "aligns with",
    "aligned with",
    "enhance",
    "enhances",
    "enhanced",
    "enhancing",
    "showcase",
    "showcases",
    "showcased",
    "showcasing",
    "emphasizing",
    "highlighting",
    "utilize",
    "utilizes",
    "utilized",
    "utilizing",
    "utilization",
    "commence",
    "commences",
    "commenced",
    "commencing",
    "in order to",
    "seamless",
    "seamlessly",
    "realm",
    "beacon",
    "synergy",
    "embark",
    "unleash",
    "serves as",
    "stands as",
    "functions as",
    "operates as",
]

MECHANICAL_OPENERS: list[str] = [
    "additionally",
    "moreover",
    "furthermore",
    "in conclusion",
    "ultimately",
    "notably",
    "essentially",
    "consequently",
    "nevertheless",
    "nonetheless",
]

STRUCTURAL_CLICHES: list[tuple[str, str]] = [
    (
        r",\s+(?:highlighting|underscoring|ensuring|fostering|showcasing|emphasizing|reflecting)\b",
        "Trailing present-participle (-ing) puffery tail",
    ),
    (
        r"\bnot just\b[^.!?]{1,60}\bbut\b",
        "Binary contrast / negative parallelism ('not just ... but')",
    ),
    (
        r"\bnot only\b[^.!?]{1,60}\bbut also\b",
        "Binary contrast / negative parallelism ('not only ... but also')",
    ),
    (
        r"\bfar from being\b",
        "Rhetorical contrast cliché ('far from being')",
    ),
    (
        r"\bhere's the thing\b|\blet me be clear\b|\bwhat nobody tells you\b|\bin today's fast-paced\b|\bonly time will tell\b|\bmarks a pivotal\b|\bstands as a testament\b|\bonly through sustained\b",
        "Throat-clearing opener or fake-profound cliché",
    ),
]

AI_ARTIFACTS_RE = re.compile(
    r"\b(?:oaicite|contentReference|turn\d+search\d+|utm_source|utm_medium)\b",
    re.IGNORECASE,
)

# Parenthetical span matching standard academic multi-source citations (APA/Harvard/etc.)
# e.g., "(Warren et al., 2008; Zhou et al., 2021)" or "(Bino et al., 2019; Australian Museum, n.d.)"
CITATION_PAREN_RE = re.compile(
    r"\((?=[^()]*?(?:\b(?:19|20)\d{2}[a-z]?\b|\bn\.d\.))[^()]*;[^()]*\)"
)

# Heuristic Oxford comma detector: "...word, word, and/or word"
OXFORD_COMMA_RE = re.compile(
    r"\b[A-Za-z0-9'-]+(?:\s+[A-Za-z0-9'-]+){0,3},\s+[A-Za-z0-9'-]+(?:\s+[A-Za-z0-9'-]+){0,3},\s+(?:and|or)\s+",
    re.IGNORECASE,
)

SENTENCE_SPLIT_RE = re.compile(r"(?<=[.!?])\s+(?=[A-Z0-9\"'])")


def _line_number(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def _snippet(text: str, start: int, end: int, pad: int = 24) -> str:
    left = max(0, start - pad)
    right = min(len(text), end + pad)
    return text[left:right].replace("\n", " ").strip()


def _citation_spans(text: str) -> list[tuple[int, int]]:
    return [(m.start(), m.end()) for m in CITATION_PAREN_RE.finditer(text)]


def _in_spans(pos: int, spans: list[tuple[int, int]]) -> bool:
    return any(start <= pos < end for start, end in spans)


def analyze_text(text: str) -> dict[str, Any]:
    errors: list[dict[str, Any]] = []
    warnings: list[dict[str, Any]] = []
    cit_spans = _citation_spans(text)
    exempt_semicolons = 0

    # 1. Punctuation checks
    for char, label in [
        ("\u2014", "em dash (—)"),
        ("\u2013", "en dash (–)"),
    ]:
        for m in re.finditer(re.escape(char), text):
            errors.append(
                {
                    "type": "punctuation",
                    "rule": f"Banned {label}",
                    "line": _line_number(text, m.start()),
                    "match": m.group(0),
                    "context": _snippet(text, m.start(), m.end()),
                }
            )

    # Semicolons: flag prose semicolons, exempt multi-source academic parenthetical citations
    for m in re.finditer(";", text):
        if _in_spans(m.start(), cit_spans):
            exempt_semicolons += 1
            continue
        errors.append(
            {
                "type": "punctuation",
                "rule": "Banned semicolon (;) in prose",
                "line": _line_number(text, m.start()),
                "match": m.group(0),
                "context": _snippet(text, m.start(), m.end()),
            }
        )

    # Double hyphens (skip markdown horizontal rules '---' or table separators)
    for m in re.finditer(r"(?<!-)(--)(?!-)", text):
        errors.append(
            {
                "type": "punctuation",
                "rule": "Banned double hyphen (--)",
                "line": _line_number(text, m.start()),
                "match": m.group(0),
                "context": _snippet(text, m.start(), m.end()),
            }
        )

    # 2. Curly quotes
    for char, label in CURLY_QUOTES.items():
        for m in re.finditer(re.escape(char), text):
            errors.append(
                {
                    "type": "typography",
                    "rule": f"Banned curly quote ({label})",
                    "line": _line_number(text, m.start()),
                    "match": m.group(0),
                    "context": _snippet(text, m.start(), m.end()),
                }
            )

    # 3. Invisible Unicode characters
    for char, label in INVISIBLE_CHARS.items():
        for m in re.finditer(re.escape(char), text):
            errors.append(
                {
                    "type": "unicode",
                    "rule": f"Invisible/non-ASCII space: {label}",
                    "line": _line_number(text, m.start()),
                    "match": f"U+{ord(char):04X}",
                    "context": _snippet(text, m.start(), m.end()),
                }
            )

    # 4. AI citation / tracking artifacts
    for m in AI_ARTIFACTS_RE.finditer(text):
        errors.append(
            {
                "type": "artifact",
                "rule": "AI citation or tracking artifact",
                "line": _line_number(text, m.start()),
                "match": m.group(0),
                "context": _snippet(text, m.start(), m.end()),
            }
        )

    # 5. Tier 1 banned AI vocabulary
    for phrase in BANNED_WORDS:
        pattern = re.compile(rf"\b{re.escape(phrase)}\b", re.IGNORECASE)
        for m in pattern.finditer(text):
            errors.append(
                {
                    "type": "vocabulary",
                    "rule": f"Banned AI word/phrase: '{phrase}'",
                    "line": _line_number(text, m.start()),
                    "match": m.group(0),
                    "context": _snippet(text, m.start(), m.end()),
                }
            )

    # 6. Mechanical sentence openers
    for opener in MECHANICAL_OPENERS:
        pattern = re.compile(
            rf"(?:^|[.!?]\s+|\n+)\s*({re.escape(opener)})(?=\s*,|\b)",
            re.IGNORECASE,
        )
        for m in pattern.finditer(text):
            errors.append(
                {
                    "type": "opener",
                    "rule": f"Banned mechanical opener: '{opener}'",
                    "line": _line_number(text, m.start(1)),
                    "match": m.group(1),
                    "context": _snippet(text, m.start(1), m.end(1)),
                }
            )

    # 7. Structural & rhetorical AI clichés
    for regex_str, rule_desc in STRUCTURAL_CLICHES:
        for m in re.finditer(regex_str, text, re.IGNORECASE):
            errors.append(
                {
                    "type": "structure",
                    "rule": rule_desc,
                    "line": _line_number(text, m.start()),
                    "match": m.group(0).strip(),
                    "context": _snippet(text, m.start(), m.end()),
                }
            )

    # 8. Heuristic Oxford comma warning
    for m in OXFORD_COMMA_RE.finditer(text):
        warnings.append(
            {
                "type": "oxford_comma",
                "rule": "Possible Oxford (serial) comma — verify manually",
                "line": _line_number(text, m.start()),
                "match": m.group(0).strip(),
                "context": _snippet(text, m.start(), m.end()),
            }
        )

    # 9. Sentence length & burstiness stats
    cleaned_for_sentences = " ".join(text.split())
    raw_sentences = (
        [s.strip() for s in SENTENCE_SPLIT_RE.split(cleaned_for_sentences) if s.strip()]
        if cleaned_for_sentences
        else []
    )
    lengths = [len(re.findall(r"\b\w+(?:'\w+)?\b", s)) for s in raw_sentences]
    lengths = [n for n in lengths if n > 0]

    stats: dict[str, Any] = {
        "sentence_count": len(lengths),
        "word_count": sum(lengths),
        "min_sentence_words": min(lengths) if lengths else 0,
        "max_sentence_words": max(lengths) if lengths else 0,
        "mean_sentence_words": round(sum(lengths) / len(lengths), 2) if lengths else 0.0,
        "stddev_sentence_words": 0.0,
        "exempt_citation_semicolons": exempt_semicolons,
    }
    if len(lengths) >= 2:
        mean = sum(lengths) / len(lengths)
        variance = sum((x - mean) ** 2 for x in lengths) / len(lengths)
        stddev = math.sqrt(variance)
        stats["stddev_sentence_words"] = round(stddev, 2)
        if len(lengths) >= 4 and stddev < 3.5:
            warnings.append(
                {
                    "type": "burstiness",
                    "rule": (
                        f"Low burstiness detected (std dev {stddev:.2f} < 3.5 across "
                        f"{len(lengths)} sentences). Mix shorter and longer sentences."
                    ),
                    "line": 0,
                    "match": f"stddev={stddev:.2f}",
                    "context": f"lengths={lengths}",
                }
            )

    return {
        "passed": len(errors) == 0,
        "error_count": len(errors),
        "warning_count": len(warnings),
        "stats": stats,
        "errors": errors,
        "warnings": warnings,
    }


def _print_report(result: dict[str, Any]) -> None:
    stats = result["stats"]
    status = "PASS" if result["passed"] else "FAIL"
    print(f"Tabir Lint Report: {status}")
    print(
        f"Sentences: {stats['sentence_count']} | Words: {stats['word_count']} | "
        f"Length min/mean/max: {stats['min_sentence_words']}/"
        f"{stats['mean_sentence_words']}/{stats['max_sentence_words']} | "
        f"Burstiness (stddev): {stats['stddev_sentence_words']} | "
        f"Exempt APA citation ';': {stats['exempt_citation_semicolons']}"
    )
    print(f"Errors: {result['error_count']} | Warnings: {result['warning_count']}")

    if result["errors"]:
        print("\n[ERRORS]")
        for item in result["errors"]:
            print(f"  L{item['line']} [{item['type']}] {item['rule']} -> \"{item['context']}\"")

    if result["warnings"]:
        print("\n[WARNINGS]")
        for item in result["warnings"]:
            loc = f"L{item['line']} " if item["line"] > 0 else ""
            print(f"  {loc}[{item['type']}] {item['rule']} -> \"{item['context']}\"")


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Deterministic Stage 1 & burstiness lint check for Tabir output."
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="Path to a UTF-8 text file to check. Reads stdin if omitted.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Print structured JSON output instead of human-readable report.",
    )
    args = parser.parse_args()

    try:
        if args.file:
            path = Path(args.file)
            if not path.exists():
                print(f"Error: file not found: {path}", file=sys.stderr)
                return 2
            text = path.read_text(encoding="utf-8")
        else:
            if hasattr(sys.stdin, "reconfigure"):
                sys.stdin.reconfigure(encoding="utf-8")
            text = sys.stdin.read()
    except OSError as exc:
        print(f"Error reading input: {exc}", file=sys.stderr)
        return 2

    result = analyze_text(text)

    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        _print_report(result)

    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
