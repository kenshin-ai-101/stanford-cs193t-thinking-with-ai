#!/usr/bin/env python3
"""
CS193T Assignment 6 (Option 4: Executable Claude Code Hook)
PostToolUse / Pre-Publish validator for Kenshin's WeChat & GitHub Markdown articles.
Checks:
  1. Hardcoded API key / secret leaks (sk-..., ghp_..., AIza...)
  2. Uncited financial / percentage claims (numbers with $, %, B, M without a markdown link or [source] tag on the same line/paragraph)
  3. Generic AI sycophancy / cliché openers ("总而言之", "毫无疑问", "在当今快速发展的时代")
Exit code 0 = PASS, 2 = BLOCK (Claude Code hook convention for blocking feedback).
"""
import re
import sys
from pathlib import Path

SECRET_PATTERNS = [
    (r"sk-[A-Za-z0-9]{20,}", "Possible OpenAI/Anthropic API key"),
    (r"ghp_[A-Za-z0-9]{20,}", "Possible GitHub Personal Access Token"),
    (r"AIza[0-9A-Za-z\-_]{20,}", "Possible Google API key"),
]

CLICHE_PATTERNS = [
    "在当今快速发展的时代",
    "毫无疑问，AI将彻底改变一切",
    "总而言之，机遇与挑战并存",
]

FINANCIAL_CLAIM_RE = re.compile(r"(\$\d[\d.,]*[BMKbmk]?|\d+(?:\.\d+)?%)")
CITATION_RE = re.compile(r"(\[[^\]]+\]\(https?://[^)]+\)|\[来源[:：][^\]]+\]|\(来源[:：][^)]+\))")

def check_file(path: Path) -> list[str]:
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []

    # 1. Secret scan
    for pattern, label in SECRET_PATTERNS:
        if re.search(pattern, text):
            errors.append(f"[SECRET LEAK] {label} detected in {path.name}")

    # 2. Cliché scan
    for phrase in CLICHE_PATTERNS:
        if phrase in text:
            errors.append(f"[AI CLICHE] Generic cliché detected: '{phrase}'")

    # 3. Uncited numeric/financial claims per paragraph
    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip() and not p.strip().startswith("#")]
    for idx, para in enumerate(paragraphs, 1):
        if FINANCIAL_CLAIM_RE.search(para) and not CITATION_RE.search(para):
            preview = para.replace("\n", " ")[:70]
            errors.append(f"[UNCITED CLAIM] Paragraph {idx} has numeric/financial claim without source link: '{preview}...'")

    return errors

def main():
    if len(sys.argv) < 2:
        print("Usage: verify_article_claims.py <markdown_file>")
        sys.exit(1)
    target = Path(sys.argv[1])
    errors = check_file(target)
    if errors:
        print(f"HOOK BLOCKED ({target.name}) — {len(errors)} violation(s):")
        for e in errors:
            print(f"  - {e}")
        sys.exit(2)
    print(f"HOOK PASSED ({target.name}) — 0 violations.")
    sys.exit(0)

if __name__ == "__main__":
    main()
