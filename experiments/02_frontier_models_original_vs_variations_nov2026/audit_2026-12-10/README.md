# Audit of Putnam-AXIOM keys, texts and grader (12-10-2026)

- `changelogs/`: row-level changelogs (variations, originals, flagged-not-changed, list of changed rows).
- `final_stats.json`, `final_stats.txt`, `clean_cmp.txt`, `table.md`: re-score outputs (per model: legacy grader and old keys vs grader v2 and corrected keys).
- `changelog_stats.json`: counts of changed rows.
- `scripts/`: the scripts used (paths are placeholders: `<repo>` is a clone of this repo, `<workdir>` a scratch folder with the pristine v4 files and QA outputs). Reference only.

QA roles: reviewers Gemini 4 Neon (xhigh, Antigravity CLI, Google plan, no tools) and GPT-6 Astra (xhigh, Codex CLI, Vals plan, no tools); adjudicator and patch writer Claude Opus 5.5 (Claude Code, Stanford grant) with sympy; verification of patched data by Gemini 4 Carbon (high) and Gemini 4 Neon (xhigh). GPT-6.2 Astra Ultra was requested but the Vals Codex plan hit its usage limit (until Dec 16), and the Stanford Codex workspace had no credits left; Astra xhigh ran the first pass instead.
