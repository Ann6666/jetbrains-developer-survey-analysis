import pandas as pd
import numpy as np
from functools import reduce

def wide_prefix_to_long(df: pd.DataFrame, sep: str = "::") -> pd.DataFrame: #for 2022 year should be use '.'
   
    base_cols = [c for c in df.columns if sep not in c]
    base = df[base_cols].copy()

    pref_to_cols = {}
    for c in df.columns:
        if sep in c:
            pref = c.split(sep, 1)[0]
            pref_to_cols.setdefault(pref, []).append(c)

    if not pref_to_cols:
        return base

    row_id = np.arange(len(df))
    base["_row_id"] = row_id

    def build_one_prefix(prefix: str, cols: list[str]) -> pd.DataFrame:
        tmp = df[cols].copy()
        tmp["_row_id"] = row_id

        long = tmp.melt(id_vars="_row_id", value_vars=cols, value_name=prefix)
        long[prefix] = long[prefix].astype("string").str.strip().str.replace(r'\s*/\s*', ' / ', regex=True)
        long = long[long[prefix].notna() & (long[prefix] != "")]

        out = (
            long.groupby("_row_id", as_index=False)[prefix]
            .agg(lambda x: ", ".join(x))
        )

        return out

    parts = [base] + [build_one_prefix(p, cols) for p, cols in pref_to_cols.items()]

    res = reduce(lambda left, right: left.merge(right, on="_row_id", how="left"), parts)
    res = res.drop(columns=["_row_id"])
    return res



df = pd.read_csv('raw_data2025.csv', dtype="string")
out = wide_prefix_to_long(df)
out.to_csv('output2025.csv')