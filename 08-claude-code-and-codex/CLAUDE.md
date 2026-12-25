# CLAUDE.md — Kenshin Shen Personal Engineering & Content Repo Rules

## Identity & Context
- Owner: Kenshin Shen (`kenshin-ai-101`), transitioning from finance to AI ("write · teach · build").
- Primary language for user-facing docs/articles: **Chinese** (keep official English technical terms, ticker symbols, and API names).

## Core Engineering Rules
1. **Zero Secret Leaks**: NEVER hardcode API keys (`sk-...`, `ghp_...`, `AIza...`), tokens, or personal credentials in code, tests, or Markdown. Always read from environment variables and provide `.env.example`.
2. **Evidence-First Financial & Tech Claims**: Any Markdown article containing financial figures (`$`, `%`, `B`, `M`) MUST include an inline source link `[Source](https://...)` in the same paragraph. Never fabricate SEC numbers or URLs.
3. **No AI Cliché Voice**: Avoid generic filler openings ("在当今快速发展的时代", "总而言之，机遇与挑战并存"). Lead with concrete data, trade-offs, or first-hand test results.
4. **Verify Before Declaring Done**: After editing any Python/TypeScript file, run the corresponding unit test or CLI script and report the real exit code and output.

## Executable Safeguards
- PostToolUse Hook: `hooks/verify_article_claims.py` automatically validates edited Markdown files for secret leaks, uncited numeric claims, and AI clichés (returns exit code 2 to block).
