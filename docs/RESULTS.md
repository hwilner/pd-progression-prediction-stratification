# Results — PD Progression Prediction & Stratification

> **Status (2026-11-07):** this is a **pre-registered results skeleton**, not a report of empirical findings. No real AMP-PD analysis has been run in this repository, and no `src/` or `tests/` tree is committed yet. Real-data work remains gated on the `pd-multimodal-subtype-discovery` subtype release and AMP-PD Tier 2 access (issue [#4](https://github.com/hwilner/pd-progression-prediction-stratification/issues/4)).
>
> **Reporting convention:** every planned empirical claim has a captioned paper-style table or figure below and is linked to the issue that authorizes it. `TBD` cells are intentional placeholders; they must be filled only from committed, reproducible artifacts after the authorizing issue closes.

## Longitudinal endpoint inventory

| Cohort | Participants with longitudinal data | Visits per participant, median (IQR) | Follow-up, years | Endpoints available | Subtype join complete | Censoring documented | Artifact |
|---|---:|---:|---:|---|---|---|---|
| PPMI | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| PDBP | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| BioFIND | TBD | TBD | TBD | TBD | TBD | TBD | TBD |
| LCC | TBD | TBD | TBD | TBD | TBD | TBD | TBD |

*Table 1. Planned cohort-level inventory of longitudinal endpoints after joining the subtype assignments from `pd-multimodal-subtype-discovery`. Authorized by issue [#4](https://github.com/hwilner/pd-progression-prediction-stratification/issues/4); values are `TBD` until the versioned endpoint table and `docs/DATA.md` are committed.*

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

*Table 6. Planned cohort-held-out transportability summary. The primary claim of this work is cross-cohort generalization, so internal cross-validation will be labeled optimistic and never substituted for this table. Authorized by issues [#9](https://github.com/hwilner/pd-progression-prediction-stratification/issues/9), [#14](https://github.com/hwilner/pd-progression-prediction-stratification/issues/14), and [#16](https://github.com/hwilner/pd-progression-prediction-stratification/issues/16).*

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
| Real-data analysis | Deferred (needs environment/data) | Blocked by the `pd-multimodal-subtype-discovery` subtype release and AMP-PD Tier 2 access via issue [#4](https://github.com/hwilner/pd-progression-prediction-stratification/issues/4). |

*Table 7. Repository-standard validation record for the 2026-11-07 maintenance run. This table records completed documentation work and explicitly marks unavailable code/data checks as deferred rather than implying they passed.*

## Software verification record — 2026-12-01

This section records what was **executed** against the committed tree on 2026-12-01. It is a record about this repository's own software, not about Parkinson's disease, and it **establishes no scientific result**. Tables 1–6 above are unchanged and remain `TBD`; the figure register above is unchanged and remains `Planned`; Table 7 is the earlier dated record for the 2026-11-07 maintenance run and is left exactly as it was.

| Run | Environment | Command | Outcome |
|---|---|---|---|
| 1 | CPython 3.11.2, Linux | `python tools/check_docs_consistency.py` | 7 checks pass: links, numbering, references, figure, code-claim, worked-examples, issue-map |
| 2 | CPython 3.11.2, Linux | `python tools/render_concept_figure.py --check` | PASS — the tracked figure is byte-identical to a fresh rendering |
| 3 | CPython 3.11.2, Linux | `python tools/check_guards.py` | PASS — 11 of 11 mutations applied, and every one caught by the check it targets |
| 4 | Fresh clone of the branch at `cbcbc6d`, CPython 3.11.2, Linux | `python tools/check_docs_consistency.py --skip issue-map` | 6 checks pass; the clone showed no working-tree modification after the run |
| 5 | Fresh clone of the branch at `cbcbc6d`, CPython 3.11.2, Linux | `python tools/render_concept_figure.py --check` | PASS |
| 6 | Fresh clone of the branch at `cbcbc6d`, CPython 3.11.2, Linux | `python tools/check_guards.py` | PASS — 11 of 11 mutations applied and caught |
| 7 | Fresh clone of `main` at `9387738` from `origin`, CPython 3.11.2, Linux | `python tools/check_docs_consistency.py` (all seven checks, including the live issue-map check) | 7 checks pass; the clone showed no working-tree modification after the run |
| 8 | Fresh clone of `main` at `9387738` from `origin`, CPython 3.11.2, Linux | `python tools/render_concept_figure.py --check` | PASS |
| 9 | Fresh clone of `main` at `9387738` from `origin`, CPython 3.11.2, Linux | `python tools/check_guards.py` | PASS — 11 of 11 mutations applied and caught |
| 10 | GitHub Actions run 46594338786 on `main` at `9387738`, Ubuntu, CPython 3.10 / 3.11 / 3.12 | `python tools/check_docs_consistency.py --skip issue-map`, `python tools/render_concept_figure.py --check`, `python tools/check_guards.py`, `python tools/check_docs_consistency.py --only issue-map` | 5 jobs green: the six offline checks and the figure check pass on 3.10, 3.11 and 3.12; the mutation harness reports 11 of 11 mutations applied and caught; the issue-map check passes |

The concept figure was additionally rendered and inspected visually; that inspection is a human check of the layout and cannot fail automatically, so it is reported here and is not part of the automated runs above.

### What changed in this run

- The concept figure was a stock illustration that did not depict this paper's pipeline, and `docs/figures/concept_figure.md` claimed both that binary assets could not be committed and that its Mermaid was the source of "the same diagram". The figure is now a deterministic SVG rendered from a committed table of nodes and edges, and the false provenance statement is removed.
- The C-index worked example counted four comparable pairs where its own survival table yields three, and the slope example never said which slope it reported. Both are corrected, and the numbers are now recomputed from the document's tables by `tools/check_docs_consistency.py`.
- The README captioned two tables "Table 1" and "Table 2", which shadowed the pre-registered tables of the same numbers in this document. The README captions are now "Plan map" and "Results status as of 2026-11-07"; the numbered tables above are unchanged.

### What this record does NOT establish

- **No empirical result of any kind.** No AMP-PD data was accessed, no cohort was analysed, and no trajectory, prediction, calibration or trial-simulation number was produced.
- **No scientific claim is verified.** The checks read this repository's own text. They cannot say whether the pre-registered protocol is the right one, whether the subtypes predict progression, or whether subtype-aware enrollment would reduce trial sample sizes.
- **The issue-map check is a repository check, not a scientific one.** It confirms that the issue numbers the documents cite exist. It does not evaluate whether the work those issues describe has been done.
- **The `code-claim` check is a ratchet, not a test of the analysis.** It fails only when `src/` or `tests/` appears while the documentation still describes the analysis code as uncommitted. It runs no model.
- **Coverage was not measured.** The checks verify named claims; they are not a statement that every sentence in the documentation is correct.
- **The continuous-integration run confirms execution, not correctness.** Run 46594338786 shows that the checks run as documented on three Python versions and that every mutation is caught. It does not show that the documentation is right: the workflow was added by the same work that produced this record.
