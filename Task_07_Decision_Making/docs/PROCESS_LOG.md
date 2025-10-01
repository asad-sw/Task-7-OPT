
# Process Log

**Analyst:** Asad Waghdhare  
**Date:** 2025-10-01  
**Repository:** `Task_07_Decision_Making`

## Steps
1. Copied season CSVs to `data/` (not committed). Verified schema with `scripts/00_descriptives.py --inspect`.
2. Generated descriptive stats & plots. Saved to `outputs/desc_*`. Seed: 42.
3. Captured LLM prompts/outputs in `logs/llm_transcripts.md` (see `prompts/` for exact prompt files).
4. Quantified uncertainty via nonparametric bootstrap (B=2000) for key differences: home vs away goal diff, late-game TO rate, draw-control to goal-diff slope.
5. Ran sanity checks (missingness, duplicates, leakage heuristics) and basic significance tests (Welch t, Cliff's delta, permutation where applicable).
6. Fairness/bias pass on subgroup splits (position, class_year). Reported disparities and practical effect sizes.
7. Robustness: re-ran analyses removing top 5% observations by influence and using alternative normalizations; re-estimated CIs.
8. Wrote stakeholder report with explicit uncertainty statement and tiered recommendations. Flagged ethical/legal issues.
9. Archived run configuration to `logs/run_config.json` and created this log.

## Reproducibility
- Python 3.11+, `requirements.txt` pinned major versions.
- Random seeds: numpy=42; bootstraps use `np.random.default_rng(42)`.
- All scripts accept `--seed` and `--rename_map` (JSON path) to adapt to different schemas.

## Notes
- No PII stored; player names are optional and are never included in plots.
- If your dataset lacks some columns, scripts degrade gracefully and emit warnings.
