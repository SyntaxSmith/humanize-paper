#!/usr/bin/env python3
"""Check protected spans and semantic-risk markers before accepting a rewrite.

Usage:
    python3 verify_invariants.py source.tex revised.tex
    python3 verify_invariants.py --json source.md revised.md

Exit codes:
    0  No protected mismatch or tracked semantic-marker change found.
    1  A protected span was removed, added, or changed.
    2  Protected spans match, but semantic-risk markers changed; review manually.

This is a guardrail, not a semantic-equivalence prover. Named entities, citation
scope, discourse relations, and domain-specific terminology still need review.
Dollar-math extraction is heuristic: currency-style '$', TeX line-break '\\$'
sequences, and code forms beyond backtick spans (tilde fences, \\verb) can defeat
pairing. Parity and suspicious-span warnings flag known-bad states, but a clean
run does not prove extraction was correct.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from pathlib import Path
from typing import Dict, Iterable, List, Mapping


FLAGS = re.IGNORECASE | re.DOTALL

DISPLAY_MATH = re.compile(
    r"\\begin\{(?P<env>equation\*?|align\*?|alignat\*?|gather\*?|multline\*?|"
    r"flalign\*?|displaymath|math)\}.*?\\end\{(?P=env)\}"
    r"|(?<!\\)\$\$.*?(?<!\\)\$\$"
    r"|\\\[.*?\\\]",
    re.DOTALL,
)

MATH = re.compile(
    DISPLAY_MATH.pattern
    + r"|\\\(.*?\\\)"
    + r"|(?<!\\)\$(?!\$).*?(?<!\\)\$",
    re.DOTALL,
)

CITATION = re.compile(
    r"\\(?:cite|citep|citet|citealp|citealt|parencite|textcite|autocite)"
    r"\*?(?:\[[^\]]*\]){0,2}\{[^{}]*\}"
)

CROSS_REFERENCE = re.compile(
    r"\\(?:ref|eqref|autoref|cref|Cref|pageref|label)\*?\{[^{}]*\}"
)

URL_OR_PATH = re.compile(
    r"\\(?:url|path)\{[^{}]*\}|\\href\{[^{}]*\}\{[^{}]*\}"
)

CODE = re.compile(r"```.*?```|`[^`\n]+`", re.DOTALL)

NUMBER_CORE = (
    r"[+\-−]?"
    r"(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?"
    r"(?:[eE][+\-]?\d+)?(?:[kKmMbB])?"
)
UNIT = (
    r"(?:%|‰|pp|points?|ms|s|sec(?:onds?)?|min(?:utes?)?|h(?:ours?)?|"
    r"KB|MB|GB|TB|KiB|MiB|GiB|TiB|Hz|kHz|MHz|GHz|"
    r"epochs?|steps?|tokens?|tasks?|datasets?|runs?|seeds?|parameters?)"
)
NUMBER = re.compile(
    rf"(?<![A-Za-z0-9_]){NUMBER_CORE}(?:\s*[–—-]\s*{NUMBER_CORE})?"
    rf"(?:\s*{UNIT})?(?![A-Za-z0-9_])"
)

NUMBER_WORD = re.compile(
    r"\b(?:zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve)\b",
    re.IGNORECASE,
)

PROTECTED_PATTERNS: Mapping[str, re.Pattern[str]] = {
    "math": MATH,
    "citation": CITATION,
    "cross_reference": CROSS_REFERENCE,
    "url_or_path": URL_OR_PATH,
    "code": CODE,
    "number_with_unit": NUMBER,
    "number_word": NUMBER_WORD,
}

RISK_PATTERNS: Mapping[str, re.Pattern[str]] = {
    "negation": re.compile(
        r"\b(?:does\s+not|do\s+not|did\s+not|is\s+not|are\s+not|was\s+not|"
        r"were\s+not|cannot|can['’]t|not|no|never|without|fails?\s+to|"
        r"lacks?|lacking|lacked)\b",
        FLAGS,
    ),
    "modality": re.compile(
        r"\b(?:may|might|could|possibly|potentially|arguably|suggests?|indicates?|"
        r"appears?|seems?|supports?)\b|\bis\s+consistent\s+with\b",
        FLAGS,
    ),
    "causality": re.compile(
        r"\b(?:causes?|caused|leads?\s+to|led\s+to|results?\s+in|resulted\s+in|"
        r"drives?|driven\s+by|enables?|because|due\s+to|demonstrates?|proves?|"
        r"attribut(?:e|es|ed|ing)\s+to)\b",
        FLAGS,
    ),
    "scope": re.compile(
        r"\b(?:all|every|each|always|across|throughout|only|limited\s+to|within|"
        r"beyond|generaliz(?:e|es|ed|ation|able)|robust(?:ness)?|universal(?:ly)?|"
        r"consistent(?:ly)?)\b",
        FLAGS,
    ),
    "aggregation": re.compile(
        r"\b(?:mean|average|median|best|worst|per[-\s]seed|per[-\s]run|"
        r"across\s+runs|all\s+runs|each\s+run|subset|full\s+set)\b",
        FLAGS,
    ),
    "claim_strength": re.compile(
        r"\b(?:novel|first|new|significant(?:ly)?|substantial(?:ly)?|multifaceted|"
        r"transformative|"
        r"outperform(?:s|ed|ing)?|matches?|competitive|state[-\s]of[-\s]the[-\s]art|sota)\b",
        FLAGS,
    ),
}


def canonical(span: str) -> str:
    """Ignore formatting whitespace but preserve lexical content and symbols."""
    return re.sub(r"\s+", " ", span.strip())


def mask_code(text: str) -> str:
    """Blank out code spans so `$` inside them cannot disturb inline-math pairing."""
    return CODE.sub(lambda m: " " * len(m.group(0)), text)


def unbalanced_math_delimiters(text: str) -> bool:
    """Odd count of unescaped single `$` outside display math and code spans."""
    stripped = DISPLAY_MATH.sub("", mask_code(text)).replace("\\$", "")
    return stripped.count("$") % 2 == 1


# Prose inside a single-$ span indicates delimiter mispairing, not real math.
TEXT_COMMAND = re.compile(
    r"\\textcolor\{[^{}]*\}\{(?:[^{}]|\{[^{}]*\})*\}"
    r"|\\text[a-z]*\{(?:[^{}]|\{[^{}]*\})*\}"
)
PROSE_IN_MATH = re.compile(r"[一-鿿。，；！？]|\.\s+[A-Z]")


def suspicious_math_spans(text: str) -> List[str]:
    """Single-$ spans containing prose; \\text{...} content is exempted first."""
    spans = []
    for match in MATH.finditer(mask_code(text)):
        span = match.group(0)
        if not span.startswith("$") or span.startswith("$$"):
            continue
        if PROSE_IN_MATH.search(TEXT_COMMAND.sub("", span)):
            spans.append(canonical(span)[:120])
    return spans


def collect(pattern: re.Pattern[str], text: str, lower: bool = False) -> Counter[str]:
    values = (canonical(match.group(0)) for match in pattern.finditer(text))
    if lower:
        values = (value.lower() for value in values)
    return Counter(values)


def counter_delta(before: Counter[str], after: Counter[str]) -> Dict[str, Dict[str, int]]:
    missing = before - after
    added = after - before
    result: Dict[str, Dict[str, int]] = {}
    if missing:
        result["missing"] = dict(sorted(missing.items()))
    if added:
        result["added"] = dict(sorted(added.items()))
    return result


def compare_category(
    patterns: Mapping[str, re.Pattern[str]], source: str, revised: str, *, lower: bool
) -> Dict[str, Dict[str, Dict[str, int]]]:
    changes: Dict[str, Dict[str, Dict[str, int]]] = {}
    for name, pattern in patterns.items():
        delta = counter_delta(
            collect(pattern, source, lower=lower),
            collect(pattern, revised, lower=lower),
        )
        if delta:
            changes[name] = delta
    return changes


def compare_texts(source: str, revised: str) -> Dict[str, object]:
    warnings: List[str] = []
    for label, text in (("source", source), ("revised", revised)):
        if unbalanced_math_delimiters(text):
            warnings.append(
                f"{label}: odd number of inline-math '$' delimiters outside code spans; "
                "math-span comparison is unreliable until the stray '$' is fixed"
            )
        for span in suspicious_math_spans(text)[:3]:
            warnings.append(
                f"{label}: suspicious inline-math span, prose inside '$...$' "
                f"(likely delimiter mispairing): {span!r}"
            )
    protected: Dict[str, Dict[str, Dict[str, int]]] = {}
    math_delta = counter_delta(
        collect(MATH, mask_code(source)),
        collect(MATH, mask_code(revised)),
    )
    if math_delta:
        protected["math"] = math_delta
    protected.update(
        compare_category(
            {k: p for k, p in PROTECTED_PATTERNS.items() if k != "math"},
            source, revised, lower=False,
        )
    )
    risks = compare_category(RISK_PATTERNS, source, revised, lower=True)
    if protected:
        status = "FAIL"
        exit_code = 1
    elif risks or warnings:
        status = "REVIEW"
        exit_code = 2
    else:
        status = "PASS"
        exit_code = 0
    return {
        "status": status,
        "exit_code": exit_code,
        "warnings": warnings,
        "protected_mismatches": protected,
        "semantic_risk_changes": risks,
        "limitations": [
            "A PASS is not proof of semantic equivalence.",
            "Review named entities, terminology identity, citation scope, and discourse relations manually.",
            "Dollar-math extraction is heuristic; currency-style '$', TeX '\\\\$', and non-backtick code can defeat pairing.",
        ],
    }


def format_delta(changes: Mapping[str, Mapping[str, Mapping[str, int]]]) -> Iterable[str]:
    for category, directions in changes.items():
        yield f"  {category}:"
        for direction, items in directions.items():
            rendered = ", ".join(
                f"{item!r}" + (f" x{count}" if count != 1 else "")
                for item, count in items.items()
            )
            yield f"    {direction}: {rendered}"


def parse_args(argv: List[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    parser.add_argument("source", type=Path)
    parser.add_argument("revised", type=Path)
    return parser.parse_args(argv)


def main(argv: List[str] | None = None) -> int:
    args = parse_args(sys.argv[1:] if argv is None else argv)
    try:
        source = args.source.read_text(encoding="utf-8")
        revised = args.revised.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    result = compare_texts(source, revised)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True))
    else:
        print(f"Invariant check: {result['status']}")
        for warning in result["warnings"]:
            print(f"Warning: {warning}")
        protected = result["protected_mismatches"]
        risks = result["semantic_risk_changes"]
        if protected:
            print("Protected-span mismatches:")
            print("\n".join(format_delta(protected)))
        if risks:
            print("Semantic-risk marker changes (manual review required):")
            print("\n".join(format_delta(risks)))
        print("Note: PASS does not prove semantic equivalence; review terminology and citation scope.")
    return int(result["exit_code"])


if __name__ == "__main__":
    raise SystemExit(main())
