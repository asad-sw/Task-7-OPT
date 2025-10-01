
#!/usr/bin/env python3
import argparse, json
from pathlib import Path
import numpy as np, pandas as pd
from utils import set_seed, load_csv, to_numeric, save_run_config

def main(args):
    rng = set_seed(args.seed)
    outdir = Path(args.output_dir)
    outdir.mkdir(parents=True, exist_ok=True)

    save_run_config(Path(args.log_dir), step="robustness", seed=args.seed, data=args.data)

    df = load_csv(args.data, args.rename_map)
    df = to_numeric(df, ["goals_for","goals_against","turnovers","draw_controls"])
    if "goal_diff" not in df.columns and all(c in df.columns for c in ["goals_for","goals_against"]):
        df["goal_diff"] = df["goals_for"] - df["goals_against"]

    results = {}

    # Baseline mean goal diff
    baseline = df["goal_diff"].mean() if "goal_diff" in df.columns else np.nan
    results["baseline_goal_diff_mean"] = None if baseline!=baseline else float(baseline)

    # Remove top pct by influence proxy: absolute goal_diff leverage
    if "goal_diff" in df.columns:
        k = max(1, int(len(df) * args.remove_top_pct / 100))
        idx = df["goal_diff"].abs().sort_values(ascending=False).head(k).index
        trimmed = df.drop(index=idx)
        results["trimmed_goal_diff_mean"] = float(trimmed["goal_diff"].mean()) if len(trimmed)>0 else None
        results["n_removed"] = int(k)

    # Alternative normalization: z-score features, regress goal_diff on z(draw_controls, turnovers) to see sign stability
    if all(c in df.columns for c in ["goal_diff","draw_controls","turnovers"]):
        from sklearn.linear_model import LinearRegression
        tmp = df[["goal_diff","draw_controls","turnovers"]].dropna()
        tmp = (tmp - tmp.mean())/tmp.std(ddof=0)
        X = tmp[["draw_controls","turnovers"]].values
        y = tmp["goal_diff"].values
        if len(tmp) >= 5:
            model = LinearRegression().fit(X,y)
            results["regression_coef"] = {"draw_controls": float(model.coef_[0]), "turnovers": float(model.coef_[1])}

    Path(outdir / "robustness_summary.json").write_text(json.dumps(results, indent=2))
    print(f"Robustness summary saved to {outdir/'robustness_summary.json'}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--rename_map", default=None)
    ap.add_argument("--remove_top_pct", type=float, default=5.0)
    ap.add_argument("--output_dir", default="outputs")
    ap.add_argument("--log_dir", default="logs")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()
    main(args)
