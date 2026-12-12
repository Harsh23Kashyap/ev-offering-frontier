# Findings: conditional vehicle availability

This is a fixed-model sensitivity and small assortment-planning study. It is not a new adoption forecast or an estimate of actual inventory effects. The source explicitly identifies availability as an assumption.

## Primary descriptive endpoint

With six of twelve eligible nameplates offered as hypothetical EV counterparts, using all released mixed-model draws under MY2030 assumptions:

| Market | Minimum across 924 six-nameplate subsets | Maximum | Spread | All twelve in pool | All market counterparts |
|---|---:|---:|---:|---:|---:|
| car | 27.595617% | 38.555126% | 10.959509pp | 44.385779% | 54.123559% |
| suv | 18.683553% | 22.603102% | 3.919549pp | 29.705189% | 46.639795% |

The range varies the selection, holding the number of launches fixed. It is not a confidence interval, a national partial-identification interval, or a measure of parameter uncertainty. Existing offerings remain. Selecting all12pool nameplates differs from offering electric counterparts to every eligible market vehicle.

## Planning controls

Standard greedy matches the exact best subset value in all 104 condition/budget combinations. Against static standalone-gain ranking it wins 6 and ties 98 with tolerance1e-10; no losses. Sixteen comparisons are the trivial shared empty/full endpoints. Greedy is standard, not a new algorithm. Exact enumeration supplies an oracle only for this twelve-group problem; no scalability claim.

| Condition | Budget with positive greedy-minus-standalone | Difference pp |
|---|---:|---:|
| car-mixed-MY2020 | 3 | 0.047798557 |
| suv-mixed-MY2020 | 10 | 0.002755014 |
| suv-mixed-MY2030 | 2 | 0.173217139 |
| suv-mixed-MY2030 | 4 | 0.019809966 |
| suv-mixed-MY2030 | 8 | 0.007394234 |
| suv-mixed-MY2030 | 9 | 0.029628951 |

## Evidence and limits

Eight conditions, 32,768 subsets, 196,608 monotonicity edges and 416 policy values independently reconstructed. Maximum direct-subset error8.94e-15. Source unchanged simulation function bodies agree pointwise on mean alternative probabilities within1.39e-17. The main-paper mixed full-availability shares are approximately 54.12% for cars and 46.64% for SUVs in the saved-input replay; original figures were visually inspected but not numerically digitized.

Source calibration, survey fitting and proprietary weighting were not reestimated.20,000 mixed coefficient rows are simulated preference draws, not new participants or independent uncertainty datasets. The twelve-nameplate pools are selected on historical sales before outcome computation; equal launch cost is authored. Results omit current supply, endogenous prices, actual dealer inventory, engineering launch costs and future preference changes.

First frozen protocol165b382; complete runner/checker/inputs37d9ae6before execution. First run failed on a missing saved-share column needed only by an upstream print statement. Narrow wrapper repair98ffe47before any completed condition; failure log retained. First complete outputs33c2e16; independent validator imports neither runner nor source functions. See first-outcome-hashes.json and FREEZE files. No tuning or outcome-based pool changes.
