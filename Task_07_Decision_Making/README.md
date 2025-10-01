
# Task_07_Decision_Making

Stakeholder-facing decision report (women's lacrosse, SU — 2024 season) derived from an earlier LLM narrative, with **ethics**, **reliability**, and **process documentation** emphasized.

## Repo Tree
```
Task_07_Decision_Making/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│ 
├── prompts/
│   ├── recommend_coach.txt
│   ├── summarize_dataset.txt
│   └── risk_tiers.txt
├── logs/
│   ├── README.md
│   └── llm_transcripts.md
├── docs/
│   ├── Stakeholder_Report.md
│   ├── PROCESS_LOG.md
│   ├── DATA_PROVENANCE.md
│   └── ETHICS_CHECKLIST.md
└── scripts/
    ├── utils.py
    ├── 00_descriptives.py
    ├── 01_uncertainty_bootstrap.py
    ├── 02_sanity_checks.py
    ├── 03_bias_fairness.py
    └── 04_robustness.py
```

## Quickstart


python -m venv .venv && source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt

# --- 2024 season ---

# 1) Descriptives
python scripts/00_descriptives.py --data data/2024_games.csv --player_data data/2024_players.csv --seed 42

# 2) Uncertainty (bootstrap CIs)
python scripts/01_uncertainty_bootstrap.py --data data/2024_games.csv --seed 42

# 3) Sanity checks
python scripts/02_sanity_checks.py --data data/2024_games.csv --player_data data/2024_players.csv --seed 42

# 4) Bias & fairness
python scripts/03_bias_fairness.py --player_data data/2024_players.csv --group position --metric goals --seed 42

# 5) Robustness
python scripts/04_robustness.py --data data/2024_games.csv --remove_top_pct 5 --seed 42


# --- 2025 season ---

# 1) Descriptives
python scripts/00_descriptives.py --data data/2025_games.csv --player_data data/2025_players.csv --seed 42

# 2) Uncertainty (bootstrap CIs)
python scripts/01_uncertainty_bootstrap.py --data data/2025_games.csv --seed 42

# 3) Sanity checks
python scripts/02_sanity_checks.py --data data/2025_games.csv --player_data data/2025_players.csv --seed 42

# 4) Bias & fairness
python scripts/03_bias_fairness.py --player_data data/2025_players.csv --group position --metric goals --seed 42

# 5) Robustness
python scripts/04_robustness.py --data data/2025_games.csv --remove_top_pct 5 --seed 42




### Schema flexibility
If your column names differ, pass `--rename_map path/to/map.json`, e.g.:
```json
{
  "GF": "goals_for",
  "GA": "goals_against",
  "SOG": "shots_on_goal",
  "TO": "turnovers"
}
```
Save that JSON and add `--rename_map my_map.json` to any script.

### Reproducibility
- Random seeds are logged to `logs/run_config.json`.
- Bootstrap defaults: `B=2000`, bias-corrected accelerated (BCa) where possible; otherwise percentile CIs.
- All figures saved under `outputs/` and referenced in the stakeholder report.

### FERPA & ethics
See `docs/ETHICS_CHECKLIST.md`. Do not commit identifiable student data.
