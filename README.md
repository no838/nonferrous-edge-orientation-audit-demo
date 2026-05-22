# Nonferrous Edge Orientation Audit Demo

This repository is a minimal demonstration package for an edge-orientation audit workflow in non-ferrous metal trade-network research.

It contains small schema-compatible demo inputs and one transparent script. It does not contain raw customs records, full derived feature tables, endpoint panels, manuscript files, submission files, local paths, secret files, or private metadata.

## Contents

- `data/demo_unit_monthly_features.csv`: toy monthly network features for three edge conventions.
- `data/demo_unit_targets.csv`: toy event labels for the same months and units.
- `scripts/run_demo_audit.py`: computes simple AUROC, DDG, and PFSR metrics from the toy inputs.
- `outputs/demo_audit_metrics.csv`: output produced by the demo script.

## Run

```bash
python scripts/run_demo_audit.py \
  --features data/demo_unit_monthly_features.csv \
  --targets data/demo_unit_targets.csv \
  --out outputs/demo_audit_metrics.csv
```

## Scope

The package is illustrative. It is intended to show file structure, variable names, and metric definitions, not to reproduce the full empirical results.
