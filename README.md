# Reference Ledger

[Study website](https://harsh23kashyap.github.io/reference-field-ledger/)

An independent reanalysis of Tapan Parikh’s **One-Word Census**. The comparison desk makes reference sensitivity visible: select two models, omit a source family from their references, inspect normalized answers, and download the comparison with a local note.

## Findings and scope

The tagged source scorer reproduces all 44 rounded paper scores and 5,439 valid replies. Across 946 unordered pairs, 89 reverse under at least one of 19 source-family omissions. Rank correlations remain 0.968–1.000; the two rank extremes remain fixed. These are deterministic sensitivity results on the published July 2026 snapshot, not confidence intervals or quality rankings. The paper already reports roster robustness and cautions against adjacent-rank interpretations; no novelty claim is made for reference dependence.

The extension recomputes 880 target/reference cells and exposes their category-level terms. No new model calls, human judgments or current-endpoint claims are involved. Source normalization is reused; an independent arithmetic checker does not independently establish its semantic correctness.

## Reproduce

Python 3.12+ and Node 22+:

```sh
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python acquire.py
python verify_release.py
python -m http.server 4650 --directory site
```

`acquire.py` fetches hash-pinned files from the historical published tag and the author’s later license grant. `verify_release.py` checks seals, independently recomputes terms, runs a fresh isolated reproduction and compares all five canonical result files byte for byte. It also checks the website projection and all 946 pairs × 20 reference fields. NumPy 2.4.4 is pinned. No full model service is needed.

## Sources and attribution

- [The One-Word Census](https://arxiv.org/abs/2607.12796v2), read in full including appendices.
- [Low-Cost Assays](https://arxiv.org/abs/2609.30012v2), read in full.
- [Published source](https://github.com/tap2k/modelun/tree/consensus-arxiv-v2/studies/consensus), commit `0d9e633941a3b693407519e01c840f4e264674ec`.

Source data, stimuli and transcripts © 2026 Tapan Parikh, CC BY 4.0. Source code MIT. The historical tag does not contain license files: the separate later grant at `ee1b9d0acf1627cebddd7e2a843e46ad3ae06fec` is retained under `third_party/`. Normalized projections and sensitivity calculations are modifications. No endorsement is implied. Human category-norm data is not redistributed. PDFs are not bundled.

`PROTOCOL.md`, `FROZEN.json`, the first preflight failure and first-output hashes preserve the execution record. Family labels are metadata, not independent randomized labs. The finite panel has convenience categories and at most four replies per cell. No population inference or model capability benefit follows.

The interface uses semantic controls, visible focus, a finite optional walkthrough and reduced-motion preference handling. Manual spoken-reader, OS-level reduced-motion, 200% zoom and external usability testing are not claimed.
