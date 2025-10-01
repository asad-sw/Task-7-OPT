
#!/usr/bin/env python3
import argparse, json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import stats
from utils import set_seed, load_csv, to_numeric, save_run_config, effect_size_cohens_d

def disparity_table(pf, group, metric):
    out = []
    for g, sub in pf.groupby(group):
        out.append({"group": g, "n": int(len(sub)), "mean": float(sub[metric].mean()), "std": float(sub[metric].std(ddof=1))})
    res = pd.DataFrame(out).sort_values("mean", ascending=False)
    return res

def main(args):
    rng = set_seed(args.seed)
    outdir = Path(args.output_dir)
    outdir.mkdir(parents=True, exist_ok=True)

    save_run_config(Path(args.log_dir), step="bias_fairness", seed=args.seed, player_data=args.player_data)

    pf = load_csv(args.player_data, args.rename_map)
    # Normalize by minutes if available
    if "minutes" in pf.columns and args.metric in pf.columns:
        pf[args.metric + "_per60"] = pf[args.metric] / pf["minutes"].replace(0, np.nan) * 60
        metric = args.metric + "_per60"
    else:
        metric = args.metric

    pf = to_numeric(pf, [metric])  # this does nothing if already numeric

    # Compute disparities
    res = disparity_table(pf, args.group, metric)
    res.to_csv(outdir / f"fairness_{args.group}_{metric}.csv", index=False)

    # Pairwise effect sizes (max gap)
    groups = [g for g,_ in pf.groupby(args.group)]
    effects = []
    for i in range(len(groups)):
        for j in range(i+1, len(groups)):
            a = pf.loc[pf[args.group]==groups[i], metric]
            b = pf.loc[pf[args.group]==groups[j], metric]
            d = effect_size_cohens_d(a,b)
            effects.append({"a": str(groups[i]), "b": str(groups[j]), "cohens_d": None if d!=d else float(d)})
    Path(outdir / f"fairness_effect_sizes_{args.group}_{metric}.json").write_text(json.dumps(effects, indent=2))

    print(f"Fairness outputs saved to {outdir}")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--player_data", required=True)
    ap.add_argument("--group", default="position", help="e.g., position or class_year")
    ap.add_argument("--metric", default="goals")
    ap.add_argument("--rename_map", default=None)
    ap.add_argument("--output_dir", default="outputs")
    ap.add_argument("--log_dir", default="logs")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()
    main(args)
