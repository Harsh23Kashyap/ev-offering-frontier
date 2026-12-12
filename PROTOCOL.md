# Availability in a fixed electric-vehicle choice model

Prospective protocol,12December2026. Freeze this document, input identity, runner and independent checker before calculating new scenario or subset choice shares. Source numerical inputs have been loaded only for structure inspection, not new choice outcomes.

## Source and scope

Forsythe, Gillingham, Michalek and Whitefoot, PNAS120(23),e2219396120(2023), DOI10.1073/pnas.2219396120. Full main article508XML-derived lines and39-page supplement1338layout lines read; mainFigure3 and SIpage19 visually inspected. Source repo crforsythe/DrivingElectrificationReplication at72b0e47620eac4ea8ada45c0bfa40cab7232cd45, MIT. Full MarketSimulation.py and README read. Upstream ASC-refined.dat SHA2560ec0e7f10d10a44313a5068e46edcb6d4ff55523b75f3d527d9d3dfdf4c972b0 (8564972bytes), Gitblob6865919400fac60ded8ec58505dbceb4ff91b7cf. Narrow allowlisted legacy-data reader, including documented Int64Index→Index compatibility mapping. No arbitrary source imports or fitted-model reestimation. These objects hold1207car/1216SUV existing alternatives; simple model1coefficient row, mixed model20000simulation draws. Draws are NOT20000respondents or independent parameter-uncertainty replications.

Question: conditional on these fixed demand-model inputs, how much do availability and which nameplates get electric counterparts change the implied BEV choice share? The paper explicitly states ubiquitous availability and sufficient supply as assumptions. This is an operational sensitivity and assortment-planning extension, not a correction to the authors' claim, a new assortment theorem, a market forecast or a causal estimate.

## Eight fixed conditions

Both car/SUV markets, simple/mixed models, and source scenarios MY2020(200mile range,1.4828price multiplier) and MY2030(300miles,1price multiplier). Preserve source relative300mile centering, acceleration unchanged, fastcharging present, inheritedASC and operating-cost multipliers carCV.4724/carHEV.7397/SUVCV.4467/SUVHEV.7444. Existing alternatives unchanged; no new fuel-price assumption. Original price/acc/oc/bev/bevRange/hev columns intersect source coefficient columns exactly as upstream calculates; do not invent omitted brand or PHEV effects. Set nobevFC=0 for new and existing alternatives as predictNewVehicles does.

Calculate full-market original and all-hypothetical-counterpart choice shares using unchanged upstream function AST with only its actual dependencies supplied, not the module's heavyweight fitting imports. Independently reconstruct choices from input arrays with stable log-sum-exp arithmetic. Check pointwise alternative probabilities with tolerance2e-10. Differences in floating arithmetic/NumPy/pandas versions must be explicit. Saved objects, not full estimation or proprietary weighting, are the reproduction boundary. Do not claim precise digitization of paper figure bars.

## Fixed availability cohort and endpoints

For each market, sum original Sales across CV/HEV rows by Nameplate. Sort descending total sales, then nameplate lexicographically. The first12nameplates form the fixed planning pool BEFORE choice results. A nameplate launch adds electric counterparts to ALL its CV/HEV trim rows; do not mislabel trims as independent nameplate launches. Existing BEV/PHEV offerings remain. Other unselected CV/HEV nameplates receive no new counterpart. List pool names,trimcounts and historical sales coverage. Equal launch slots are authored constraints, not measured engineering cost.

Enumerate ALL4096subsets for every condition, including empty/full pool. For each draw i, define base total exponential utility D_i, existing BEV exponential utility B_i, and new counterpart mass w_ig per pool nameplate. For subset S calculate mean_i[(B_i+sum_g∈S w_ig)/(D_i+sum_g∈S w_ig)]. The runner may normalize all masses by D_i. Use all20000released mixed-model rows, not a favorable sample. Enumerate with Gray-code incremental sums, retaining every subset value. No Monte Carlo resampling, seed search, split tuning or confidence interval is justified here: exact enumeration over a fixed finite fitted model is descriptive. All uncertainty/generalization gaps remain visible.

For every launch budget k=0..12 report exact minimum/maximum choice shares over all size-k subsets. Primary descriptive endpoint: maximum-minus-minimum at k=6 in MY2030 mixed for each of the two markets, reported separately. This measures dependence on which of the12eligible nameplates are offered, not national uncertainty or unavailable-market share bounds. Also report all eight conditions and all budgets, not just favorable endpoints. Full12pool and full-market all-counterpart scenarios are different reference points; label both.

## Planning policies and strong controls

1. Standard greedy marginal total-BEV-share increase, recomputing each step; tie within1e-14 uses lowest index.
2. Strong static standalone-lift control: rank the12individual one-launch gains once, descending, index ties.
3. Historical-sales order (pool index order).
4. Fixed SHA256 nameplate order, sorting sha256('availability-order|'+market+'|'+nameplate).
5. Exact best subset for each budget, explicitly an oracle available because4096subsets were exhaustively evaluated, not a deployable scalability result.

Report per-budget greedy-minus-standalone and greedy-to-optimum gap, wins/ties/losses with tolerance1e-10. Positive optimization gains would be conditional fixed-model findings; exact-oracle superiority is by construction. No algorithmic novelty, held-out preference gain, improved forecasting or new real-world adoption is established. The group objective is monotone/submodular because for each draw its added-BEV mass has decreasing positive marginal gain; attribute this to the ordinary mixed-logit assortment structure, not discovery.

## Independent validation and preservation

Independent checker MUST NOT import the runner. It may share the narrowly allowlisted raw input reader. Reconstruct new-vehicle arrays directly; compute denominators with independent row/chunk loops, compare all8full scenarios and all32768subset values to tolerance2e-10. Direct per-subset sums instead of Gray-code updates. Independently reconstruct all budget extrema, policy rankings and greedy steps; check monotonicity of each of the196608directed subset additions. Compare source AST probabilities to the independent reconstruction. Preserve all first technical failures and outputs. Hash protocol,reader,source,runner,checker before execution. Do not modify methods or cohort after results to improve a headline.

## Application

Build an interactive local product-offering desk:12toggleable named launch groups, source-backed share calculation from saved complete subset table, exact same-budget achievable range, compare standard policies and full-availability references; finite user-triggered rollout animation; concise result and clear fixed-model scope before deeper disclosure. Let users record private notes and export chosen groups,scenario,source hashes,conditional share/range and limitations separately. No actual dealership availability/capacity data, procurement recommendation or genuine manufacturing rollout. No private survey microdata or article PDFs published. Publish attributable derived numerical results, own code, needed upstream MIT notice. No Gmail, email send or paid service.
