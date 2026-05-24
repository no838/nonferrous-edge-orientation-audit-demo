# Sanitization Check

Result: PASS

Verified on: 2026-05-25
Repository: https://github.com/no838/nonferrous-edge-orientation-audit-demo
Release scope: minimal public-safe demonstration data and code only.

The package was scanned for private markers, local filesystem markers, secret markers, and tooling markers.

No blocked marker was detected in the public demo package.

Checked exclusions:

- raw customs records
- full derived feature shards
- private endpoint panels
- manuscript submission files
- local filesystem paths
- credentials, tokens, passwords, or API keys
- author identity metadata, affiliations, acknowledgements, or funding numbers
- assistant, prompt, or internal workflow provenance

Runtime check: `scripts/run_demo_audit.py` reproduces `outputs/demo_audit_metrics.csv` from the included toy inputs when run in an environment with `numpy` and `pandas`.
