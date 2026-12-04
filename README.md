# PD Progression Prediction and Stratification

This repository plans and tracks subtype-aware longitudinal progression prediction and clinical-trial stratification for Parkinson's disease. It consumes the subtype assignments and harmonized longitudinal dataset produced by the companion repository `pd-multimodal-subtype-discovery`.

## Introduction

Parkinson's disease progression is heterogeneous, and that heterogeneity directly affects prognosis and trial power. This repository asks whether the multimodal subtypes from `pd-multimodal-subtype-discovery` predict future motor and cognitive decline better than subtype-agnostic baselines, and whether subtype-aware enrollment could reduce required clinical-trial sample sizes. The work is currently at the planning stage and remains blocked on the final subtype release from that repository plus AMP-PD Tier 2 data access.

For the audience-facing scientific framing, see [docs/INTRODUCTION.md](docs/INTRODUCTION.md).

## Extended introduction

The extended introduction gives an example-first walkthrough, prior-work gap, research questions, data sources, and scope boundaries for readers who do not already know the PD progression-modeling literature. See [docs/EXTENDED_INTRODUCTION.md](docs/EXTENDED_INTRODUCTION.md) and the captioned concept figure in [docs/figures/](docs/figures/).

## Materials and methods

The pre-registered analysis protocol is documented in [docs/METHODS.md](docs/METHODS.md). In brief:

1. Assemble versioned longitudinal endpoints (MDS-UPDRS, MoCA, milestone events, and censoring indicators) and join the subtype labels from `pd-multimodal-subtype-discovery`.
2. Fit per-subtype mixed-effects trajectory models, with participant-level splitting and covariate-adjusted slope-difference tests.
3. Benchmark subtype-agnostic, subtype-interaction, and fully per-subtype prediction models under nested cross-validation and a cohort-held-out design.
4. Evaluate calibration as well as discrimination, then simulate all-comers, enriched, and subtype-stratified 18-month trial designs.
5. Release only results that can be regenerated from committed code, seeds, and data snapshots.

### Research plan and dependencies

| Issue | Atomic work package | Planned output | Depends on |
|---|---|---|---|
| [#4](https://github.com/hwilner/pd-progression-prediction-stratification/issues/4) | Import subtypes and assemble longitudinal endpoints | Versioned endpoint table and `docs/DATA.md` | `pd-multimodal-subtype-discovery` subtype release + AMP-PD Tier 2 access |
| [#1](https://github.com/hwilner/pd-progression-prediction-stratification/issues/1) | Trajectory-modeling umbrella | Per-subtype progression curves and inference | #4 |
| [#7](https://github.com/hwilner/pd-progression-prediction-stratification/issues/7) | Trajectory plan/config | Reviewed trajectory-analysis config | #4 |
| [#10](https://github.com/hwilner/pd-progression-prediction-stratification/issues/10) | Fit mixed-effects models | Per-subtype estimates with confidence intervals | #7 |
| [#17](https://github.com/hwilner/pd-progression-prediction-stratification/issues/17) | Slope tests and trajectory figures | Test table and `reports/trajectories/` figures | #10 |
| [#3](https://github.com/hwilner/pd-progression-prediction-stratification/issues/3) | Prediction-model umbrella | Subtype-aware vs. subtype-agnostic comparison | #1 |
| [#9](https://github.com/hwilner/pd-progression-prediction-stratification/issues/9) | Pre-register evaluation protocol | `config/evaluation_protocol.yaml` + protocol note | #1 |
| [#12](https://github.com/hwilner/pd-progression-prediction-stratification/issues/12) | Baseline progression models | Tested subtype-agnostic baselines and fold metrics | #9 |
| [#16](https://github.com/hwilner/pd-progression-prediction-stratification/issues/16) | Subtype-aware model comparison | Head-to-head cohort-held-out comparison | #12 |
| [#18](https://github.com/hwilner/pd-progression-prediction-stratification/issues/18) | Calibration analysis | Calibration curves and summary under `reports/models/` | #16 |
| [#2](https://github.com/hwilner/pd-progression-prediction-stratification/issues/2) | Trial-stratification umbrella | Simulation and cross-cohort validation | #3 |
| [#6](https://github.com/hwilner/pd-progression-prediction-stratification/issues/6) | Enrichment simulation | Power and sample-size tables | #3 |
| [#14](https://github.com/hwilner/pd-progression-prediction-stratification/issues/14) | Cross-cohort benefit check | Per-cohort stratification-benefit table | #6 |
| [#11](https://github.com/hwilner/pd-progression-prediction-stratification/issues/11) | Stratification report | Consolidated `reports/stratification/` report | #6 |
| [#5](https://github.com/hwilner/pd-progression-prediction-stratification/issues/5) | Write-up and release umbrella | Manuscript, model release, and handoff | #2 |
| [#8](https://github.com/hwilner/pd-progression-prediction-stratification/issues/8) | Figure and table scripts | One-command regeneration of main outputs | #2 |
| [#13](https://github.com/hwilner/pd-progression-prediction-stratification/issues/13) | Manuscript draft | Complete draft in `manuscript/` | #8 |
| [#15](https://github.com/hwilner/pd-progression-prediction-stratification/issues/15) | Reproducibility re-run and release | Clean-environment verification and tagged release | #8 |
| [#19](https://github.com/hwilner/pd-progression-prediction-stratification/issues/19) | Later-work handoff README | Model and benchmark-interface handoff notes | #8 |

*Plan map. Atomic research-plan map for all 19 open issues. Umbrella issues are retained for tracking; executable work happens in their child issues.*

## Results

No real-data progression, prediction, or trial-simulation results have been produced yet. The paper-style result shells, figure register, and validation record are pre-registered in [docs/RESULTS.md](docs/RESULTS.md) so that future empirical outputs land directly in captioned tables and figures linked to their authorizing issues.

| Result area | Current status | First unblocked path |
|---|---|---|
| Longitudinal endpoint inventory | Not run | #4 after the `pd-multimodal-subtype-discovery` subtype release and AMP-PD Tier 2 access |
| Subtype-specific trajectories | Not run | #4 → #7 → #10 → #17 |
| Progression prediction | Not run | #1 → #9 → #12 → #16 → #18 |
| Trial-stratification simulation | Not run | #3 → #6 → #14 → #11 |
| Manuscript/release package | Not run | #2 → #8 → #13/#15/#19 |
| Local synthetic test suite | Deferred (needs code) | #12 introduces the promised `src/` + `tests/` scaffolding |

*Results status as of 2026-11-07. All empirical cells remain intentionally blank until their authorizing issue closes; heavy real-data compute is deferred because it requires restricted data and the downstream environment.*

## What is included

| Path | Contents | Status |
|---|---|---|
| `docs/` | Introduction, extended introduction, methods, generated concept figures, and paper-style results skeleton | Present |
| `tools/` | Repository checks and the concept-figure renderer | Present |
| `src/` | Longitudinal and survival-model utilities | Planned; begins with #12 |
| `tests/` | Synthetic tests | Planned; begins with #12 |
| `reports/`, `results/`, `config/`, `manuscript/` | Analysis outputs, configurations, and manuscript | Planned; issue-gated |

## Use and validation

There is no analysis code in the current tree: `src/` and `tests/` are the implementation deliverables of issue #12, so there is no synthetic test suite for model behaviour to run. What *is* executable today is the repository's own documentation tooling, which checks the claims these documents make about themselves:

```bash
python tools/check_docs_consistency.py         # links, numbering, references, figure, worked examples
python tools/render_concept_figure.py --check  # the tracked figure matches its renderer
python tools/check_guards.py                   # proves that each of those checks can fail
```

Continuous integration runs the first two on every push. When issue #12 lands the baseline-model scaffolding, the expected validation command for the analysis code will be:

```bash
python -m pytest -q
```

Until then, claims about model behavior should be treated as planned work. Real-data analyses are deferred because they need AMP-PD Tier 2 access, the companion subtype artifacts, and the downstream compute environment.

## Documentation

- [Introduction for new readers](docs/INTRODUCTION.md)
- [Extended introduction (no background assumed)](docs/EXTENDED_INTRODUCTION.md)
- [Methods, decisions, and hygiene rules](docs/METHODS.md)
- [Pre-registered paper-style results](docs/RESULTS.md)
- [Concept figure source and image](docs/figures/concept_figure.md)

## Keywords

Parkinson's disease, progression, survival analysis, clinical trials, stratification, reproducible research.
