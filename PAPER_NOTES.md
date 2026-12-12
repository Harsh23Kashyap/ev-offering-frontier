# Kate Whitefoot — vehicle availability and electric-vehicle choice

This file preserves the pre-execution intake snapshot from commit `165b382`. The study is now complete: see [FINDINGS.md](FINDINGS.md) for actual results and [README.md](README.md) for the implemented planner and reproduction checks. Statements below about work not yet run describe that earlier snapshot.

## Source

Forsythe, Gillingham, Michalek and Whitefoot, “Technology advancement is driving electric vehicle adoption,” PNAS120(23),e2219396120 (2023). DOI10.1073/pnas.2219396120. [Open article](https://pmc.ncbi.nlm.nih.gov/articles/PMC10265978/). This is a methodological starting point, not a claim to cover her latest work. Article and supplement CC BY-NC-ND4.0; retained privately and linked, not relicensed as our code.

## Reading completed

All508 lines of the main article XML-derived text, including methods, limitations and data availability; all1338 lines of the39-page supporting-information layout text, including all25tables and37figure captions and references. Inspected actual main Figure3 and rendered supplement page19/FigureS6; other figure plots have not been visually inspected or digitized. Read the full upstream Estimation/README.txt and MarketSimulation.py through EOF. No full-repository reading or source execution claimed. Exact files and hashes appear in sources/reading-ledger.json.

## What the paper establishes

A stated-preference survey of734 car and862SUV buyers with15 choice tasks each supports substantial willingness to pay for technological improvements. Mixed logit models in willingness-to-pay space accommodate heterogeneous preferences; the independent normal coefficient assumption is a modelling choice. Not identifying a change in underlying preferences does not establish that preferences were unchanged. Source uncertainty intervals are not new experimental results here.

The market-wide scenarios calibrate alternative-specific constants to MY2020 shares, create a hypothetical electric counterpart to every conventional/hybrid model, and retain the counterpart's unobserved attributes. MY2030 assumes300-mile range, zero price premium, fast charging and lower operating costs. Demand is modelled conditional on sufficient supply and ubiquitous availability; no equilibrium supply-side prediction is made. Cars andSUVs exclude pickup trucks. Results use stated rather than observed future purchase choices. Demographic weights rely on proprietary Maritz data; the full weighting procedure cannot be reproduced from public inputs.

## Inspectable extension, not yet run

Investigate how the same released choice model responds when only a subset of hypothetical electric alternatives is available, with a useful product-offering planning application. Preserve the full-availability scenario as a benchmark and compare selection with strong conventional controls. Before doing so, inspect the saved ASC objects and coefficient draws and freeze cohort, policies, endpoints and independent checker. No numerical extension finding exists yet. Availability is an existing source limitation; this project must not claim the idea or standard assortment optimization as novel.

## Reproduction boundary

GitHub pin72b0e47620eac4ea8ada45c0bfa40cab7232cd45. README says some complete fitted results live separately on CMU Box; no fitted model directory was identified in the pinned tree. Saved ASC market-simulation objects are listed publicly. A download is in progress; their content is not yet inspected. No untrusted pickle has been executed. Main source simulation uses finite draws with fixed seed, not additional survey respondents or independent uncertainty replications. Any later study must distinguish those units and avoid fake sampling intervals.

## Acquisition limitations retained

PMC PDF endpoints returned a browser check/reCAPTCHA and were not bypassed. Official EuropePMC fullTextXML and supplementaryFiles endpoints successfully supplied article text, supporting PDF and figures. The old NCBI OA API returned404. Raw GitHub code and ASC downloads remain live; slow observation is not treated as a completed download. No inference or source model execution has occurred.
