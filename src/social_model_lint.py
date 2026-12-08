#!/usr/bin/env python3
"""
Context-Aware Social-Model & Structural Accessibility Linter: src/social_model_lint.py
Zero-dependency Python 3 CLI & pre-commit guard enforcing disability-affirming
engineering terminology and structural SVG accessibility semantics.

Design Philosophy (Social Model of Disability):
  1. Never police how disabled authors describe their own lived experience.
  2. Automatically respect quotes, academic citations, and critical analysis.
  3. Separate architectural engineering defaults (`ARCHITECTURAL`, fails CI)
     from contextual phrasing advisories (`ADVISORY`, informational only).
  4. Audit compiled SVG artifacts for screen-reader semantics (`<title>`,
     `<desc>`, `role="img"`, and `aria-labelledby`).

License: MIT (Borealis Serenity Hedling, 2026)
"""

import argparse
import hashlib
import json
import re
import sys
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Dict, List, Pattern, Sequence, Tuple

TARGET_EXTENSIONS = {".md", ".py", ".svg", ".html", ".txt", ".rst"}
IGNORE_DIRS = {".git", "__pycache__", "node_modules", ".venv", "venv", "build"}

@dataclass(frozen=True)
class LintRule:
    rule_id: str
    severity: str          # "ARCHITECTURAL" (fails CI) | "ADVISORY" (informational only)
    pattern: str
    replacement: str
    rationale: str

CANONICAL_RULES: Sequence[LintRule] = (
    # --- Tier 1: Architectural & Normative Engineering Defaults ---
    LintRule(
        rule_id="SM-ARCH-01",
        severity="ARCHITECTURAL",
        pattern=r"\bnormal\s+vision\b",
        replacement="CIE Trichromatic Basis (Identity) / standard trichromacy",
        rationale="Treats three-cone trichromacy as an unexamined human default rather than a photometric coordinate basis.",
    ),
    LintRule(
        rule_id="SM-ARCH-02",
        severity="ARCHITECTURAL",
        pattern=r"\btrichromacy\s*\(\s*normal\s*\)",
        replacement="CIE Trichromatic Basis (Identity)",
        rationale="Replaces clinical 'Normal' label with neutral optical basis terminology.",
    ),
    LintRule(
        rule_id="SM-ARCH-03",
        severity="ARCHITECTURAL",
        pattern=r"\bnormal\s+users?\b",
        replacement="non-disabled users / baseline cohort",
        rationale="Frames disabled or neurodivergent users as abnormal edge cases in system design.",
    ),
    LintRule(
        rule_id="SM-ARCH-04",
        severity="ARCHITECTURAL",
        pattern=r"\bwheelchair[- ]bound\b|\bconfined\s+to\s+a\s+wheelchair\b",
        replacement="wheelchair user / person who uses a wheelchair",
        rationale="Mischaracterizes an assistive mobility prosthetic as an instrument of confinement.",
    ),
    LintRule(
        rule_id="SM-ARCH-05",
        severity="ARCHITECTURAL",
        pattern=r"\bable[- ]bodied\b",
        replacement="non-disabled",
        rationale="Locates disability in bodily comparison rather than environmental or design barriers.",
    ),
    # --- Tier 2: Contextual Advisories (Respects Community & Author Autonomy) ---
    LintRule(
        rule_id="SM-ADV-01",
        severity="ADVISORY",
        pattern=r"\bspecial\s+needs\b",
        replacement="accessibility requirements / accommodation needs / disabled",
        rationale="Advisory: Access is a statutory human right rather than a 'special' favor.",
    ),
    LintRule(
        rule_id="SM-ADV-02",
        severity="ADVISORY",
        pattern=r"\bsuffers?\s+from\s+(?:autism|adhd|dyslexia|blindness|deafness)\b",
        replacement="is autistic / has ADHD / is blind / is Deaf",
        rationale="Advisory: Many neurodivergent and Deaf/blind communities prefer neutral identity-first phrasing unless describing acute medical pain.",
    ),
)

@dataclass(frozen=True)
class LintFinding:
    file: str
    line: int
    column: int
    rule_id: str
    severity: str
    matched_text: str
    suggested_replacement: str
    rationale: str

def strip_quoted_and_code_spans(line: str) -> str:
    """Masks inline code (`...`) and quoted strings ("...") to avoid flagging citations."""
    masked = re.sub(r"`[^`]*`", lambda m: " " * len(m.group(0)), line)
    masked = re.sub(r'"[^"]*"', lambda m: " " * len(m.group(0)), masked)
    return masked

def audit_svg_structure(file_path: Path, text: str) -> List[LintFinding]:
    """
    Structural Social-Model Check: Ensures SVG artifacts expose non-visual
    semantics (<title>, <desc>, role="img", aria-labelledby) for screen readers.
    """
    findings: List[LintFinding] = []
    lower = text.lower()
    if "<svg" not in lower:
        return findings

    checks = [
        ("SM-STRUCT-01", "<title", "Missing <title> inside <svg>", "Add <title id='...'> inside <svg>"),
        ("SM-STRUCT-02", "<desc", "Missing <desc> inside <svg>", "Add <desc id='...'> describing visual geometry and text"),
        ("SM-STRUCT-03", 'role="img"', 'Missing role="img" on <svg>', 'Add role="img" to root <svg> element'),
        ("SM-STRUCT-04", "aria-labelledby=", "Missing aria-labelledby on <svg>", 'Link <title> and <desc> via aria-labelledby="..."'),
    ]

    for rule_id, needle, matched, suggestion in checks:
        if needle not in lower:
            findings.append(
                LintFinding(
                    file=str(file_path),
                    line=1,
                    column=1,
                    rule_id=rule_id,
                    severity="ARCHITECTURAL",
                    matched_text=matched,
                    suggested_replacement=suggestion,
                    rationale="Social-model structural barrier: SVG lacks full screen-reader accessibility semantics.",
                )
            )
    return findings

def scan_file(
    file_path: Path,
    compiled_rules: List[Tuple[LintRule, Pattern[str]]],
    strict_quotes: bool = False,
) -> List[LintFinding]:
    findings: List[LintFinding] = []
    try:
        text = file_path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return findings

    if file_path.suffix.lower() == ".svg":
        findings.extend(audit_svg_structure(file_path, text))

    in_fenced_code = False
    in_references = False

    for line_num, raw_line in enumerate(text.splitlines(), start=1):
        stripped = raw_line.strip()

        if stripped.startswith("```"):
            in_fenced_code = not in_fenced_code
            continue

        if re.match(r"^##+\s+References\b", stripped, re.IGNORECASE):
            in_references = True

        if not strict_quotes:
            if in_fenced_code or in_references or stripped.startswith(">"):
                continue

        if "social-model-lint: ignore" in raw_line:
            continue

        scan_target = raw_line if strict_quotes else strip_quoted_and_code_spans(raw_line)

        for rule, regex in compiled_rules:
            for match in regex.finditer(scan_target):
                findings.append(
                    LintFinding(
                        file=str(file_path),
                        line=line_num,
                        column=match.start() + 1,
                        rule_id=rule.rule_id,
                        severity=rule.severity,
                        matched_text=match.group(0),
                        suggested_replacement=rule.replacement,
                        rationale=rule.rationale,
                    )
                )
    return findings

def iter_target_files(paths: Sequence[Path]) -> List[Path]:
    collected: List[Path] = []
    for p in paths:
        if not p.exists():
            continue
        if p.is_file() and p.suffix.lower() in TARGET_EXTENSIONS and p.name != "social_model_lint.py":
            collected.append(p)
        elif p.is_dir():
            for child in sorted(p.rglob("*")):
                if any(part in IGNORE_DIRS for part in child.parts):
                    continue
                if (
                    child.is_file()
                    and child.suffix.lower() in TARGET_EXTENSIONS
                    and child.name != "social_model_lint.py"
                ):
                    collected.append(child)
    return sorted(set(collected))

def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Context-Aware Social-Model & Structural Accessibility Linter."
    )
    parser.add_argument("targets", nargs="*", default=["."], help="Files or directories to scan.")
    parser.add_argument("--strict-quotes", action="store_true", help="Also scan inside quotes, blockquotes, and references.")
    parser.add_argument("--json-out", type=Path, default=None, help="Write SHA-256 audit receipt JSON.")
    args = parser.parse_args(argv)

    files = iter_target_files([Path(t) for t in args.targets])
    compiled = [(r, re.compile(r.pattern, re.IGNORECASE)) for r in CANONICAL_RULES]

    findings: List[LintFinding] = []
    for f in files:
        findings.extend(scan_file(f, compiled, strict_quotes=args.strict_quotes))

    arch_findings = [f for f in findings if f.severity == "ARCHITECTURAL"]
    adv_findings = [f for f in findings if f.severity == "ADVISORY"]

    payload: Dict[str, object] = {
        "linter": "src/social_model_lint.py",
        "version": "1.0.0",
        "files_scanned": len(files),
        "architectural_barriers": len(arch_findings),
        "contextual_advisories": len(adv_findings),
        "status": "PASS" if len(arch_findings) == 0 else "FAIL",
        "findings": [asdict(f) for f in findings],
    }
    receipt_hash = hashlib.sha256(
        json.dumps(payload, sort_keys=True, ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    payload["sha256_receipt"] = receipt_hash

    print("=" * 84)
    print(f"SOCIAL-MODEL & STRUCTURAL ACCESSIBILITY AUDIT | Scanned {len(files)} file(s)")
    print("=" * 84)

    for item in findings:
        print(f"[{item.severity} | {item.rule_id}] {item.file}:{item.line}:{item.column}")

print(f"  Matched    : {item.matched_text}")
print(f"  Suggestion : {item.suggested_replacement}")
print(f"  Context    : {item.rationale}\n")
print(
f"Summary: {len(arch_findings)} architectural barrier(s), "
f"{len(adv_findings)} contextual advisory(ies) -> Status: {payload['status']}"
)
print(f"SHA-256 Receipt: {receipt_hash}")
print("=" * 84)
if args.json_out:
args.json_out.parent.mkdir(parents=True, exist_ok=True)
args.json_out.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
return 1 if arch_findings else 0
if name == "main":
sys.exit(main())

