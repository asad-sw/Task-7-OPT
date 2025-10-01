
import json
import numpy as np
import pandas as pd
from pathlib import Path

def set_seed(seed: int = 42):
    rng = np.random.default_rng(seed)
    return rng

def load_csv(path, rename_map_path=None):
    df = pd.read_csv(path)
    if rename_map_path:
        mapping = json.load(open(rename_map_path))
        df = df.rename(columns=mapping)
    return df

def safe_cols(df, candidates):
    present = [c for c in candidates if c in df.columns]
    return present

def to_numeric(df, cols):
    for c in cols:
        if c in df.columns:
            df[c] = pd.to_numeric(df[c], errors="coerce")
    return df

def save_run_config(log_dir, **kwargs):
    p = Path(log_dir) / "run_config.json"
    p.write_text(json.dumps(kwargs, indent=2))

def effect_size_cohens_d(a, b):
    a = pd.Series(a).dropna()
    b = pd.Series(b).dropna()
    if len(a) < 2 or len(b) < 2:
        return np.nan
    na, nb = len(a), len(b)
    s1, s2 = a.std(ddof=1), b.std(ddof=1)
    sp = np.sqrt(((na-1)*s1**2 + (nb-1)*s2**2) / (na + nb - 2))
    if sp == 0:
        return np.nan
    return (a.mean() - b.mean()) / sp
