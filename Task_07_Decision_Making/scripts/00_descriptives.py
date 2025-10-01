
#!/usr/bin/env python3
import argparse, json
from pathlib import Path
import numpy as np, pandas as pd
import matplotlib.pyplot as plt
from utils import set_seed, load_csv, safe_cols, to_numeric, save_run_config

def main(args):
    rng = set_seed(args.seed)

    outdir = Path(args.output_dir)
    outdir.mkdir(parents=True, exist_ok=True)

    save_run_config(Path(args.log_dir), step="descriptives", seed=args.seed, data=args.data, player_data=args.player_data, rename_map=args.rename_map)

    df = load_csv(args.data, args.rename_map)
    num_cols = ["goals_for","goals_against","shots_on_goal","turnovers","ground_balls","draw_controls"]
    df = to_numeric(df, num_cols)
    if "goal_diff" not in df.columns and all(c in df.columns for c in ["goals_for","goals_against"]):
        df["goal_diff"] = df["goals_for"] - df["goals_against"]

    # Basic summary
    summary = df.describe(include="all").T
    summary.to_csv(outdir / "desc_summary.csv", index=True)

    # Home vs away
    if "home_away" in df.columns and "goal_diff" in df.columns:
        grp = df.groupby("home_away")["goal_diff"].agg(["mean","std","count"])
        grp.to_csv(outdir / "desc_home_away_goal_diff.csv")

    # Draw control share vs goal diff
    if all(c in df.columns for c in ["draw_controls","ground_balls","goal_diff"]):
        # draw share proxy: draw_controls / (draw_controls + opponent draws) -> if absent, use rank within game/set
        # Fallback: normalize draw_controls by z-score
        x = (df["draw_controls"] - df["draw_controls"].mean()) / df["draw_controls"].std(ddof=0)
        plt.figure()
        plt.scatter(x, df["goal_diff"])
        plt.xlabel("Draw control (standardized)")
        plt.ylabel("Goal differential")
        plt.title("Draw control vs Goal Differential")
        plt.tight_layout()
        plt.savefig(outdir / "desc_draw_vs_goal_diff.png", dpi=200)
        plt.close()

    # Player level summaries
    if args.player_data and Path(args.player_data).exists():
        pf = load_csv(args.player_data, args.rename_map)
        pf = to_numeric(pf, ["minutes","shots","goals","assists","turnovers","ground_balls"])
        # Accuracy by minute window proxy: goals/shots, grouped by 0-20, 20-40, 40-60
        if "shots" in pf.columns and "goals" in pf.columns and "minutes" in pf.columns:
            pf["acc"] = np.where(pf["shots"]>0, pf["goals"]/pf["shots"], np.nan)
            bins = [0,20,40,60,120]
            labels = ["0-20","20-40","40-60","60+"]
            pf["min_bin"] = pd.cut(pf["minutes"], bins=bins, labels=labels, right=False)
            acc = pf.groupby("min_bin")["acc"].mean()
            acc.to_csv(outdir / "desc_accuracy_by_min_bin.csv")

    print(f"Descriptives complete. Outputs at {outdir}")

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
