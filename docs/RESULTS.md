# Results — PD Progression Prediction & Stratification

> **Status (2026-11-07):** this is a **pre-registered results skeleton**, not a report of empirical findings. No real AMP-PD analysis has been run in this repository, and no `src/` or `tests/` tree is committed yet. Real-data work remains gated on Paper 1 subtype release and AMP-PD Tier 2 access (issue [#4](https://github.com/hwilner/pd-progression-prediction-stratification/issues/4)).
>
> **Reporting convention:** every planned empirical claim has a captioned paper-style table or figure below and is linked to the issue that authorizes it. `TBD` cells are intentional placeholders; they must be filled only from committed, reproducible artifacts after the authorizing issue closes.

## Longitudinal endpoint inventory

| Cohort | Participants with longitudinal data | Visits per participant, median (IQR) | Follow-up, years | Endpoints available | Subtype join complete | Censoring documented | Artifact |
|---|---:|---:|---:|---|---|---|---|
| PPMI | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| PDBP | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| BioFIND | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| LCC | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

*Table 1. Planned cohort-level inventory of longitudinal endpoints after joining Paper 1 subtype assignments. Authorized by issue [#4](https://github.com/hwilner/pd-progression-prediction-stratification/issues/4); values are `TBD` until the versioned endpoint table and `docs/DATA.md` are committed.*

## Subtype-specific progression trajectories

| Endpoint | Subtype | Participants | Person-visits | Annual slope | 95% CI | Subtype × time test | Artifact |
|---|---|---:|---:|---:|---|---|---|
| MDS-UPDRS total | Subtype 1 | TBD | TBD | TBD | TBD | TBD | TBD |
| MDS-UPDRS total | Subtype 2 | TBD | TBD | TBD | TBD | TBD | TBD |
| MDS-UPDRS total | Additional subtypes | TBD | TBD | TBD | TBD | TBD | TBD |
| MoCA | Subtype 1 | TBD | TBD | TBD | TBD | TBD | TBD |
| MoCA | Subtype 2 | TBD | TBD | TBD | TBD | TBD | TBD |
| MoCA | Additional subtypes | TBD | TBD | TBD | TBD | TBD | TBD |

*Table 2. Pre-registered per-subtype mixed-effects trajectory estimates and covariate-adjusted slope-difference tests. Planning is authorized by issue [#7](https://github.com/hwilner/pd-progression-prediction-stratification/issues/7), model fitting by issue [#10](https://github.com/hwilner/pd-progression-prediction-stratification/issues/10), and inference/figures by issue [#17](https://github.com/hwilner/pd-progression-prediction-stratification/issues/17), under umbrella issue [#1](https://github.com/hwilner/pd-progression-prediction-stratification/issues/1).*

## Progression-prediction model comparison

| Model configuration | Training/evaluation design | Cohort-held-out C-index or AUC | 95% CI | Brier score | Calibration slope | Decision vs. baseline | Artifact |
|---|---|---:|---:|---:|---:|---|---|
| Subtype-agnostic baseline | Nested participant-level CV + held-out cohort | TBD | TBD | TBD | TBD | Reference | TBD |
| Subtype covariate + interactions | Identical splits | TBD | TBD | TBD | TBD | TBD | TBD |
| Fully per-subtype models | Identical splits | TBD | TBD | TBD | TBD | TBD | TBD |

*Table 3. Head-to-head comparison of subtype-aware and subtype-agnostic progression prediction. The protocol is authorized by issue [#9](https://github.com/hwilner/pd-progression-prediction-stratification/issues/9), baselines by issue [#12](https://github.com/hwilner/pd-progression-prediction-stratification/issues/12), subtype-aware comparison by issue [#16](https://github.com/hwilner/pd-progression-prediction-stratification/issues/16), and calibration follow-up by issue [#18](https://github.com/hwilner/pd-progression-prediction-stratification/issues/18), under umbrella issue [#3](https://github.com/hwilner/pd-progression-prediction-stratification/issues/3).*

## Calibration and clinical-risk utility

| Model | Held-out cohort | Calibration intercept | Calibration slope | Time-dependent Brier score | Decision-curve net benefit | Interpretation | Artifact |
|---|---|---:|---:|---:|---:|---|---|
| Subtype-agnostic baseline | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| Subtype covariate + interactions | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| Fully per-subtype models | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

*Table 4. Planned calibration and risk-utility assessment for the final models. Calibration is mandatory before release under issue [#18](https://github.com/hwilner/pd-progression-prediction-stratification/issues/18); a model with good ranking but poor calibration is not releasable under the methods hygiene rules.*

## Trial-stratification simulation

| Design | Trial duration | Assumed treatment effect | Required N for 80% power | Relative N vs. all-comers | 95% simulation interval | Artifact |
|---|---:|---:|---:|---:|---:|---|
| All-comers | 18 months | 30% slowing | TBD | 1.00 | TBD | TBD |
| Fast-subtype enriched | 18 months | 30% slowing | TBD | TBD | TBD | TBD |
| Subtype-stratified randomization | 18 months | 30% slowing | TBD | TBD | TBD | TBD |

*Table 5. Pre-registered power and sample-size comparison for simulated placebo-controlled trials. Implementation is authorized by issue [#6](https://github.com/hwilner/pd-progression-prediction-stratification/issues/6), with reporting under issue [#11](https://github.com/hwilner/pd-progression-prediction-stratification/issues/11) and cross-cohort checking under issue [#14](https://github.com/hwilner/pd-progression-prediction-stratification/issues/14), under umbrella issue [#2](https://github.com/hwilner/pd-progression-prediction-stratification/issues/2).*

## Cross-cohort transportability

| Held-out cohort | Trajectory transport metric | Prediction C-index/AUC change vs. internal CV | Calibration change | Sample-size reduction | Failure mode, if any | Artifact |
|---|---|---:|---:|---:|---|---|
| PPMI | TBD | TBD | TBD | TBD | TBD | TBD |
| PDBP | TBD | TBD | TBD | TBD | TBD | TBD |
| BioFIND | TBD | TBD | TBD | TBD | TBD | TBD |
| LCC | TBD | TBD | TBD | TBD | TBD | TBD |

*Table 6. Planned cohort-held-out transportability summary. The primary Paper 2 claim is cross-cohort generalization, so internal cross-validation will be labeled optimistic and never substituted for this table. Authorized by issues [#9](https://github.com/hwilner/pd-progression-prediction-stratification/issues/9), [#14](https://github.com/hwilner/pd-progression-prediction-stratification/issues/14), and [#16](https://github.com/hwilner/pd-progression-prediction-stratification/issues/16).*

## Planned figures

| Figure | Planned content | Data source | Authorizing issue | Status |
|---|---|---|---|---|
| Figure 1 | Subtype-specific fitted trajectories with observed longitudinal means and confidence bands | Committed trajectory artifacts | [#17](https://github.com/hwilner/pd-progression-prediction-stratification/issues/17) | Planned |
| Figure 2 | Cohort-held-out discrimination and calibration panels for baseline vs. subtype-aware models | Committed model predictions | [#18](https://github.com/hwilner/pd-progression-prediction-stratification/issues/18) | Planned |
| Figure 3 | Power/sample-size curves for all-comers, enriched, and subtype-stratified trial designs | Committed simulation artifacts | [#6](https://github.com/hwilner/pd-progression-prediction-stratification/issues/6), [#11](https://github.com/hwilner/pd-progression-prediction-stratification/issues/11) | Planned |

*Figure register. Rendering scripts and committed outputs are the deliverable of issue [#8](https://github.com/hwilner/pd-progression-prediction-stratification/issues/8); manuscript assembly, release, and handoff remain separate under issues [#13](https://github.com/hwilner/pd-progression-prediction-stratification/issues/13), [#15](https://github.com/hwilner/pd-progression-prediction-stratification/issues/15), and [#19](https://github.com/hwilner/pd-progression-prediction-stratification/issues/19).*

## Validation and audit record

| Check | Result this run | Evidence / next action |
|---|---|---|
| Required README sections | Fixed | README now has Introduction, Extended introduction, Materials and methods, and Results sections. |
| Paper-style results reporting | Fixed | This file adds captioned Tables 1–7 and a planned figure register, each linked to authorizing issues. |
| Atomic issue backlog | Pass | 19 open issues; umbrellas #1/#2/#3/#5 decomposed into issues #6–#19 with dependency notes. |
| Google-style docstrings | Not applicable | No code is committed yet; first code acceptance check is issue [#12](https://github.com/hwilner/pd-progression-prediction-stratification/issues/12). |
| Cheap test suite | Deferred (needs code) | `src/` and `tests/` are planned deliverables, not present in the current tree; the README no longer presents them as committed. |
| Real-data analysis | Deferred (needs environment/data) | Blocked by Paper 1 subtype release and AMP-PD Tier 2 access via issue [#4](https://github.com/hwilner/pd-progression-prediction-stratification/issues/4). |

*Table 7. Repository-standard validation record for the 2026-11-07 maintenance run. This table records completed documentation work and explicitly marks unavailable code/data checks as deferred rather than implying they passed.*
