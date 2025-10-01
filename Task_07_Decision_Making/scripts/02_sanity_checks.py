
#!/usr/bin/env python3
import argparse, json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
from utils import set_seed, load_csv, to_numeric, save_run_config, effect_size_cohens_d

def main(args):
    rng = set_seed(args.seed)
    outdir = Path(args.output_dir)
    outdir.mkdir(parents=True, exist_ok=True)

    save_run_config(Path(args.log_dir), step="sanity_checks", seed=args.seed, data=args.data, player_data=args.player_data)

    df = load_csv(args.data, args.rename_map)
    df = to_numeric(df, ["goals_for","goals_against","turnovers","shots_on_goal","ground_balls"])

    checks = {}

    # Missingness
    miss = df.isna().mean().sort_values(ascending=False).to_dict()
    checks["missingness_rate"] = miss

    # Duplicates by (game_date, opponent)
    subset = [c for c in ["game_date","opponent"] if c in df.columns]
    if subset:
        dups = int(df.duplicated(subset=subset).sum())
        checks["duplicate_rows"] = dups

    # Leakage heuristic: columns that perfectly correlate with outcome
    if "goal_diff" not in df.columns and "goals_for" in df.columns and "goals_against" in df.columns:
        df["goal_diff"] = df["goals_for"] - df["goals_against"]
    if "goal_diff" in df.columns:
        corr = df.select_dtypes(include=[np.number]).corr(numeric_only=True)["goal_diff"].drop("goal_diff", errors="ignore").abs().sort_values(ascending=False)
        checks["top_correlations_with_goal_diff"] = corr.head(5).to_dict()

    # Significance example: home vs away goal_diff
    if "home_away" in df.columns and "goal_diff" in df.columns:
        groups = df.dropna(subset=["home_away","goal_diff"]).groupby("home_away")["goal_diff"]
        if len(groups) >= 2:
            vals = [v for _, v in groups]
            t, p = stats.ttest_ind(vals[0], vals[1], equal_var=False, nan_policy="omit")
            d = effect_size_cohens_d(vals[0], vals[1])
            checks["home_vs_away_goal_diff_ttest"] = {"t": float(t), "p": float(p), "cohens_d": float(d) if d==d else None}

    # Export
    (outdir / "checks_summary.json").write_text(json.dumps(checks, indent=2))
    Path("logs/checks_summary.json").write_text(json.dumps(checks, indent=2))
    print(f"Sanity checks written to {outdir/'checks_summary.json'} and logs/checks_summary.json")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--player_data", default=None)
    ap.add_argument("--rename_map", default=None)
    ap.add_argument("--output_dir", default="outputs")
    ap.add_argument("--log_dir", default="logs")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()
    main(args)
