#!/usr/bin/env python3
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


FEATURE = "directional_imbalance"


def auc_score(scores: np.ndarray, labels: np.ndarray) -> float:
    scores = np.asarray(scores, dtype=float)
    labels = np.asarray(labels, dtype=int)
    n_pos = int((labels == 1).sum())
    n_neg = int((labels == 0).sum())
    if n_pos == 0 or n_neg == 0:
        return float("nan")
    order = np.argsort(scores)
    ranks = np.empty_like(order, dtype=float)
    ranks[order] = np.arange(1, len(scores) + 1)
    return float((ranks[labels == 1].sum() - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg))


def convention_auc(features: pd.DataFrame, targets: pd.DataFrame, convention: str) -> float:
    sub = features[features["edge_convention"] == convention].copy()
    joined = sub.merge(
        targets[["metal", "scale", "unit_id", "layer", "period", "target_id", "event"]],
        on=["metal", "scale", "unit_id", "layer", "period"],
        how="inner",
    )
    return auc_score(joined[FEATURE].to_numpy(), joined["event"].to_numpy())


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--features", required=True)
    parser.add_argument("--targets", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()

    features = pd.read_csv(args.features, dtype={"unit_id": str})
    targets = pd.read_csv(args.targets, dtype={"unit_id": str})
    rows = []
    keys = ["metal", "scale", "unit_id", "layer", "target_id", "horizon"]
    for key, tsub in targets.groupby(keys, sort=False):
        metal, scale, unit_id, layer, target_id, horizon = key
        fsub = features[
            (features["metal"] == metal)
            & (features["scale"] == scale)
            & (features["unit_id"] == unit_id)
            & (features["layer"] == layer)
        ]
        rp = convention_auc(fsub, tsub, "reporter_partner")
        sym = convention_auc(fsub, tsub, "symmetrized")
        phy = convention_auc(fsub, tsub, "repaired_physical_flow")
        ddg = rp - sym
        pfsr = np.nan if abs(rp - 0.5) < 1e-12 else (phy - 0.5) / (rp - 0.5)
        rows.append(
            {
                "metal": metal,
                "scale": scale,
                "unit_id": unit_id,
                "layer": layer,
                "target_id": target_id,
                "horizon": horizon,
                "AUC_reporter_partner": rp,
                "AUC_symmetrized": sym,
                "AUC_repaired_physical_flow": phy,
                "DDG": ddg,
                "PFSR": pfsr,
            }
        )
    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    pd.DataFrame(rows).to_csv(out, index=False)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
