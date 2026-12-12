# Offerline

Which electric vehicles get offered changes which ones can be chosen. This is a small, fully enumerated availability study and interactive offering planner built from the released vehicle-choice inputs of Forsythe, Gillingham, Michalek and Whitefoot (PNAS 2023).

[Interactive planner](https://harsh23kashyap.github.io/ev-offering-frontier/) · [Findings](FINDINGS.md) · [Prospective protocol](PROTOCOL.md)

With six of twelve historically popular nameplates offered as hypothetical electric counterparts, the fixed 2030 mixed model ranges from 27.60% to 38.56% BEV choice share for cars, and 18.68% to 22.60% for SUVs. These are ranges over subsets within the chosen pool, not confidence intervals or national adoption forecasts. All original offerings remain available.

The ordinary greedy policy reaches the exact best value at all 104 tested condition/budget combinations, but ties the strong static standalone-gain control in 98 of them. Sixteen of those comparisons are trivial shared empty/full endpoints. No new optimization algorithm or improved forecasting is established. Read FINDINGS.md for all conditions and the six nonzero differences.

## What is in this repository

- Frozen inputs: 1,207 existing car and 1,216 SUV alternatives; the released simple coefficient row and all 20,000 mixed-model coefficient draws per market. No individual survey records are included.
- Every one of 4,096 offering subsets in eight fixed conditions, with numerical checks against unchanged upstream simulation function bodies.
- A separate log-domain oracle reconstructs all 32,768 subset values, 196,608 monotonicity edges and 416 policy values without importing the runner.
- A source-bound planner with twelve nameplate toggles, source scenarios, exact subset envelopes, conventional controls, a finite rollout, private notes and an actual JSON plan export.
- The first execution failure and narrow logging-wrapper repair, preserved rather than replaced by a clean success story.

## Reproduce the checks

Use Python 3.11+ and Node 22+. The original complete run used Python 3.14.7 / NumPy 2.4.4 / pandas 3.0.6; the source had an older pandas representation. The legacy source reader explicitly maps Int64Index to Index. Code fitting, proprietary Maritz weighting and current vehicle inventories were not reproduced.

```sh
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
.venv/bin/python check_release.py
node study/check_browser.mjs
```

Run the full independent numeric check in a temporary copy so the first saved validation report remains unchanged:

```sh
mkdir -p /tmp/offerline-independent-check
cp -R study inputs results /tmp/offerline-independent-check/
.venv/bin/python /tmp/offerline-independent-check/study/validate.py
```

The study runner intentionally refuses to overwrite first-results.json. To rerun it, use a separate checkout/copy with an empty results directory, retaining the first release. The first output, protocol and input hashes are recorded in the FREEZE and results manifests. `study/prepare.py` optionally derives the public numeric projections from the pinned 8.56 MB legacy source object, retained privately under sources; prepared inputs are included so normal validation does not require pickle or private files.

Serve locally with `python3 -m http.server 4435 --directory website`. The static website has no API keys, remote inference, analytics or server-side form. Notes stay in browser storage; exported notes are explicitly marked manual.

## Source and licenses

[Technology advancement is driving electric vehicle adoption](https://doi.org/10.1073/pnas.2219396120), Connor R. Forsythe, Kenneth T. Gillingham, Jeremy J. Michalek and Kate S. Whitefoot, PNAS 120(23), e2219396120, 2023. All 508 main article text lines and 1,338 lines of the 39-page supporting text were read; main Figure 3 and SI page 19 were visually checked, other figure plots were not digitized. The original paper itself identifies broad availability/sufficient supply as assumptions. This study operationalizes that existing limitation; it does not attribute a stronger forecast to the authors.

[Upstream source](https://github.com/crforsythe/DrivingElectrificationReplication/tree/72b0e47620eac4ea8ada45c0bfa40cab7232cd45), pin72b0e47620eac4ea8ada45c0bfa40cab7232cd45. Its MIT notice is retained in UPSTREAM_LICENSE.txt. Numeric input projections and exact simulation function bodies are attributed to that source. Our code is MIT. The article/supplement remain under their own CC BY-NC-ND 4.0 terms and are linked, not redistributed. Self-hosted Anton and Hanken Grotesk retain OFL notices.

## Verification limits

Actual local native checks cover all 48 model/scenario/strategy states at six launches, all 13 budgets for one condition, manual toggle/focus, finite rollout/pause, source disclosures, numeric dialog, note save/reload/clear/undo, 390px phone and 800px tablet themes, actual exported file, and real missing-data 404 with recovery. The numeric engine checks every subset export. This is not a full spoken screen-reader, OS reduced-motion, 200% zoom or exhaustive contrast audit. Hosted proof and performance state are tracked separately; local checks alone do not establish deployment.
