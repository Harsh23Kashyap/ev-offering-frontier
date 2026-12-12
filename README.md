# Offerline

Which electric vehicles get offered changes which ones can be chosen. This is a small, fully enumerated availability study and interactive offering planner built from the released vehicle-choice inputs of Forsythe, Gillingham, Michalek and Whitefoot (PNAS2023).

[Interactive planner](https://harsh23kashyap.github.io/ev-offering-frontier/) · [Findings](FINDINGS.md) · [Prospective protocol](PROTOCOL.md)

With six of twelve historically popular nameplates offered as hypothetical electric counterparts, the fixed2030mixed model ranges from27.60%to38.56%BEVchoice share for cars, and18.68%to22.60%for SUVs. These are ranges over subsets within the chosen pool, not confidence intervals or national adoption forecasts. All original offerings remain available.

The ordinary greedy policy reaches the exact best value at all104tested condition/budget combinations, but ties the strong static standalone-gain control in98of them. Sixteen of those comparisons are trivial shared empty/full endpoints. No new optimization algorithm or improved forecasting is established. Read FINDINGS.md for all conditions and the six nonzero differences.

## What is in this repository

- Frozen inputs:1207existing car and1216SUV alternatives; the released simple coefficient row and all20,000mixed-model coefficient draws per market. No individual survey records are included.
- Every one of4096offering subsets in eight fixed conditions, with numerical checks against unchanged upstream simulation function bodies.
- A separate log-domain oracle reconstructs all32768subset values,196608monotonicity edges and416policy values without importing the runner.
- A source-bound planner with12nameplate toggles, source scenarios, exact subset envelopes, conventional controls, a finite rollout, private notes and an actual JSON plan export.
- The first execution failure and narrow logging-wrapper repair, preserved rather than replaced by a clean success story.

## Reproduce the checks

Use Python3.11+ and Node22+. The original complete run used Python3.14.7/NumPy2.4.4/pandas3.0.6; the source had an older pandas representation. The legacy source reader explicitly maps Int64Index to Index. Code fitting, proprietary Maritz weighting and current vehicle inventories were not reproduced.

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

The study runner intentionally refuses to overwrite first-results.json. To rerun it, use a separate checkout/copy with an empty results directory, retaining the first release. The first output, protocol and input hashes are recorded in the FREEZE and results manifests. `study/prepare.py` optionally derives the public numeric projections from the pinned8.56MBlegacy source object, retained privately under sources; prepared inputs are included so normal validation does not require pickle or private files.

Serve locally with `python3 -m http.server 4435 --directory website`. The static website has no API keys, remote inference, analytics or server-side form. Notes stay in browser storage; exported notes are explicitly marked manual.

## Source and licenses

[Technology advancement is driving electric vehicle adoption](https://doi.org/10.1073/pnas.2219396120), ConnorR.Forsythe, KennethT.Gillingham, JeremyJ.Michalek and KateS.Whitefoot, PNAS120(23),e2219396120,2023. All508main article text lines and39-page supporting text1338lines were read; mainFigure3andSIpage19were visually checked, other figure plots were not digitized. The original paper itself identifies broad availability/sufficient supply as assumptions. This study operationalizes that existing limitation; it does not attribute a stronger forecast to the authors.

[Upstream source](https://github.com/crforsythe/DrivingElectrificationReplication/tree/72b0e47620eac4ea8ada45c0bfa40cab7232cd45), pin72b0e47620eac4ea8ada45c0bfa40cab7232cd45. Its MIT notice is retained in UPSTREAM_LICENSE.txt. Numeric input projections and exact simulation function bodies are attributed to that source. Our code is MIT. The article/supplement remain under their own CC BY-NC-ND4.0 terms and are linked, not redistributed. Self-hosted Anton and Hanken Grotesk retain OFL notices.

## Verification limits

Actual local native checks cover all48model/scenario/strategy states at six launches, all13budgets for one condition, manual toggle/focus, finite rollout/pause, source disclosures, numeric dialog, note save/reload/clear/undo, phone390/tablet800themes, actual exported file, and real missing-data404with recovery. The numeric engine checks every subset export. This is not a full spoken screen-reader, OS reduced-motion,200%zoom or exhaustive contrast audit. Hosted proof and performance state are tracked separately; local checks alone do not establish deployment.
