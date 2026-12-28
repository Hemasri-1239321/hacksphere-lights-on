"""Blackout-Weighted Error (BWE), the metric of Lights On.

Forecast below the real use: the block runs short, and each missing kWh costs 3.
Forecast above the real use: power is wasted, and each extra kWh costs 1.
Each block is divided by its own total use, so small and big blocks count equally.
Hours without a meter reading are skipped. Lower is better.
"""
import numpy as np
import pandas as pd

SHORTAGE_COST = 3
EXTRA_COST = 1


def bwe(block, actual, forecast):
    df = pd.DataFrame({
        "block": np.asarray(block),
        "actual": np.asarray(actual, dtype=float),
        "forecast": np.asarray(forecast, dtype=float),
    }).dropna()
    short = df["actual"] - df["forecast"]
    df["cost"] = np.where(short > 0, SHORTAGE_COST * short, -EXTRA_COST * short)
    total = df.groupby("block")[["cost", "actual"]].sum()
    return 100 * (total["cost"] / total["actual"]).mean()


if __name__ == "__main__":
    print("90 kWh forecast for 100 kWh used: ", bwe(["HB_01"], [100], [90]))
    print("110 kWh forecast for 100 kWh used:", bwe(["HB_01"], [100], [110]))
