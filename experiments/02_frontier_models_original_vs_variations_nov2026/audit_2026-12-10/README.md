# Audit of Putnam-AXIOM keys, texts and grader (12-10-2026)

- `changelogs/`: row-level changelogs (variations, originals, flagged-not-changed, list of changed rows).
- `final_stats.json`, `final_stats.txt`, `clean_cmp.txt`, `table.md`: re-score outputs (per model: legacy grader and old keys vs grader v2 and corrected keys).
- `changelog_stats.json`: counts of changed rows.
- `scripts/`: the scripts used (paths are placeholders: `<repo>` is a clone of this repo, `<workdir>` a scratch folder with the pristine v4 files and QA outputs). Reference only.

QA roles: reviewers Gemini 4 Neon (xhigh, Antigravity CLI, Google plan, no tools) and GPT-6 Astra (xhigh, Codex CLI, Vals plan, no tools); adjudicator and patch writer Claude Opus 5.5 (Claude Code, Stanford grant) with sympy; verification of patched data by Gemini 4 Carbon (high) and Gemini 4 Neon (xhigh). GPT-6.2 Astra Ultra was requested but the Vals Codex plan hit its usage limit (until Dec 16), and the Stanford Codex workspace had no credits left; Astra xhigh ran the first pass instead.

## Final verification on the corrected data (12-16-2026)

Gemini 4 Carbon (high) and Gemini 4 Neon (xhigh), both through the Antigravity CLI on the Google plan, reviewed all 100 groups (500 variations, 100 originals) on this branch's corrected data: 100/100 groups per lane, 0 key flags and 0 original-key flags in either lane. Remaining flags were text wording (Carbon 22) and stale names in the stored solutions (Carbon 98, Neon 118; solution text is not scored). Patched from them: "Also fine" to "Also find" (group 0), the root variable of row 63, and "parity of the size of the set" (rows 480-484); logged as round 2 in `changelogs/changelog_variations.csv`. Wording-only flags left unchanged are in `changelogs/flagged_not_changed.csv`. No key changed, so no re-score was needed. The earlier Dec 10 "final check" ran on pre-patch prompts and carries no sign-off.
