
#!/usr/bin/env python3
import argparse
from pathlib import Path
import numpy as np, pandas as pd
from utils import set_seed, load_csv, to_numeric, save_run_config

def bootstrap_ci(data, stat_fn, B=2000, rng=None, alpha=0.05):
    data = pd.Series(data).dropna().values
    if rng is None:
        rng = np.random.default_rng(42)
    stats = []
    n = len(data)
    if n == 0:
        return (np.nan, np.nan, np.nan)
    for _ in range(B):
        sample = rng.choice(data, size=n, replace=True)
        stats.append(stat_fn(sample))
    lo = np.percentile(stats, 100*alpha/2)
    hi = np.percentile(stats, 100*(1-alpha/2))
    return (np.mean(stats), lo, hi)

def main(args):
    rng = set_seed(args.seed)
    outdir = Path(args.output_dir)
    outdir.mkdir(parents=True, exist_ok=True)
    save_run_config(Path(args.log_dir), step="uncertainty", seed=args.seed, data=args.data)

    df = load_csv(args.data, args.rename_map)
    df = to_numeric(df, ["goals_for","goals_against","turnovers","draw_controls"])
    if "goal_diff" not in df.columns and all(c in df.columns for c in ["goals_for","goals_against"]):
        df["goal_diff"] = df["goals_for"] - df["goals_against"]

    results = {}

    # CI for mean goal differential
    if "goal_diff" in df.columns:
        mean_ci = bootstrap_ci(df["goal_diff"], np.mean, B=args.B, rng=rng)
        results["goal_diff_mean_bootstrap"] = {"mean": float(mean_ci[0]), "ci_lo": float(mean_ci[1]), "ci_hi": float(mean_ci[2])}

    # Difference in goal diff: home vs away
    if "home_away" in df.columns and "goal_diff" in df.columns:
        g = df.dropna(subset=["home_away","goal_diff"]).groupby("home_away")["goal_diff"].apply(list)
        if set(g.index) >= {"Home","Away"} or len(g.index)>=2:
            home = g.iloc[0]
            away = g.iloc[1]
            delta = np.mean(home) - np.mean(away)
            # bootstrap over pooled index
            pooled = np.array(home + away)
            n_h, n_a = len(home), len(away)
            stats=[]
            for _ in range(args.B):
                samp = rng.choice(pooled, size=len(pooled), replace=True)
                stats.append(np.mean(samp[:n_h]) - np.mean(samp[n_h:]))
            lo, hi = np.percentile(stats, [2.5,97.5])
            results["home_minus_away_goal_diff"] = {"delta": float(delta), "ci_lo": float(lo), "ci_hi": float(hi)}

    Path(outdir / "uncertainty_bootstrap.json").write_text(pd.Series(results).to_json(indent=2))
    print(f"Uncertainty estimates saved to {outdir/'uncertainty_bootstrap.json'}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--rename_map", default=None)
    ap.add_argument("--output_dir", default="outputs")
    ap.add_argument("--log_dir", default="logs")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--B", type=int, default=2000)
    args = ap.parse_args()
    main(args)
