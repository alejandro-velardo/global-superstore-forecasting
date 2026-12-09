"""Data-quality audit and order-level cleaning. All operations are vectorised."""

from __future__ import annotations

import numpy as np
import pandas as pd

SHIP_RANGE = {
    "Same Day": (0, 1), 
    "First Class": (1, 3), 
    "Second Class": (2, 5), 
    "Standard Class": (4, 7)
}

def audit(df: pd.DataFrame) -> pd.DataFrame:
    """One row per column: dtype, missing count/%, cardinality and an example value."""
    n = len(df)
    return pd.DataFrame(
        {
            "dtype": df.dtypes.astype(str),
            "n_missing": df.isna().sum(),
            "pct_missing": (df.isna().mean() * 100).round(2),
            "n_unique": df.nunique(dropna=True),
            "example": df.apply(lambda s: s.dropna().iloc[0] if s.notna().any() else np.nan),
        }
    ).assign(pct_unique=lambda t: (t["n_unique"] / max(n, 1) * 100).round(2))


def iqr_outlier_mask(s: pd.Series, k: float = 1.5) -> pd.Series:
    """Boolean mask of values outside [Q1 - k·IQR, Q3 + k·IQR]."""
    q1, q3 = s.quantile([0.25, 0.75])
    iqr = q3 - q1
    return (s < q1 - k * iqr) | (s > q3 + k * iqr)

def validate_orders(o: pd.DataFrame) -> None:
    mode = o["ship_mode"].astype(str)
    lo, hi = mode.map(lambda k: SHIP_RANGE[k][0]), mode.map(lambda k: SHIP_RANGE[k][1])
    assert o["ship_days"].between(lo, hi).all(), "ship_days inconsistent with ship_mode"
    assert not o["flag_ship_before_order"].any(), "ship before order"
    assert o["discount"].between(0, 1).all(), "discount outside [0, 1]"
    assert o.loc[o["postal_code"].notna(), "country"].eq("United States").all(), "postal_code outside US"
    assert o["order_date"].notna().all() and o["sales"].notna().all()

def clean_orders(df: pd.DataFrame) -> pd.DataFrame:
    """Clean order lines and add derived fields.

    Decisions:
    - drop exact duplicates and the `row_id` surrogate key;
    - drop rows without order date or sales (cannot be placed in time / no target);
    - never drop outliers or repeated order-product lines: they are flagged
      (flag_outlier_*, flag_dup_key, flag_ship_before_order) because extreme orders are real; 
      decide per model whether to cap them.
    - discount cast to float64 and rounded to 6 decimals (removes float32 noise) before binning;
    - no scaling here to avoid leakage
    """
    log = {"rows_raw": len(df)}     # we will log what each step removes

    out = df.drop(columns=["row_id"], errors="ignore").drop_duplicates()
    log["dropped_exact_dups"] = log["rows_raw"] - len(out)

    # Flag repeated order-product combinations
    if {"order_id", "product_id"} <= set(out.columns):
        out["flag_dup_key"] = out.duplicated(
            ["order_id", "product_id"], keep=False
        )

    n = len(out)
    out = out.dropna(subset=[c for c in ("order_date", "sales") if c in out.columns])
    log["dropped_missing_key"] = n - len(out)

    # a reliable order key
    out["order_key"] = (out["order_id"].astype(str) + "|" + out["customer_id"].astype(str)
                        + "|" + out["order_date"].dt.strftime("%Y-%m-%d")).astype("category")
    g = out.groupby("order_id", observed=True)
    out["flag_order_id_collision"] = (g["customer_id"].transform("nunique") > 1) | \
                                    (g["order_date"].transform("nunique") > 1)

    # a reliable product key
    out["product_key"] = (out["product_id"].astype(str) + "|" + out["product_name"].astype(str)).astype("category")

    if {"order_date", "ship_date"} <= set(out.columns):
        out["ship_days"] = (out["ship_date"] - out["order_date"]).dt.days
        out["flag_ship_before_order"] = out["ship_days"] < 0

    # Time features
    if "order_date" in out.columns:
        out["year"] = out["order_date"].dt.year
        out["quarter"] = out["order_date"].dt.quarter
        out["month"] = out["order_date"].dt.month
        out["year_month"] = out["order_date"].dt.to_period("M").dt.to_timestamp()

    # Shipping cost relative to sales
    if {"shipping_cost", "sales"} <= set(out.columns):
        out["shipping_cost_ratio"] = np.where(
            out["sales"] != 0, out["shipping_cost"] / out["sales"], np.nan
        )

    # Priority as ordered category + numeric level
    if "order_priority" in out.columns:
        prio_order = ["Low", "Medium", "High", "Critical"]
        out["order_priority"] = pd.Categorical(
            out["order_priority"], categories=prio_order, ordered=True
        )
        out["priority_level"] = out["order_priority"].cat.codes.replace(-1, np.nan)

    # Market + region (region names repeat across markets)
    if {"market", "region"} <= set(out.columns):
        out["market_region"] = (out["market"].astype(str) + " – " + out["region"].astype(str)).astype("category")

    if {"profit", "sales"} <= set(out.columns):
        out["profit_margin"] = np.where(out["sales"] != 0, out["profit"] / out["sales"], np.nan)
        out["is_loss"] = out["profit"] < 0

    if {"sales", "quantity"} <= set(out.columns):
        out["unit_price"] = out["sales"] / out["quantity"].replace(0, np.nan)

    if "discount" in out.columns:
        out["discount"] = out["discount"].astype("float64").round(6)
        out["discount_band"] = pd.cut(
            out["discount"],
            bins=[-np.inf, 0, 0.1, 0.2, 0.3, 0.5, np.inf],
            labels=["0", "(0,10]", "(10,20]", "(20,30]", "(30,50]", ">50"],
        )

    # Pre-discount unit price: sales / (quantity * (1 - discount))
    if {"sales", "quantity", "discount"} <= set(out.columns):
        denom = out["quantity"] * (1 - out["discount"])
        out["list_price"] = out["sales"] / denom.replace(0, np.nan)

    for col in ("sales", "profit"):
        if col in out.columns:
            out[f"flag_outlier_{col}"] = iqr_outlier_mask(out[col])

    out = out.sort_values("order_date", kind="stable").reset_index(drop=True)
    log["rows_clean"] = len(out)
    out.attrs["cleaning_log"] = log
    validate_orders(out)

    return out
