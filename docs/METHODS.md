# Methods — PD Progression Prediction & Stratification

> **Audience:** new contributors. This document states what is done, what is intended, which analytical decisions are made versus open, and the hygiene rules every analysis must follow. This repository builds on the companion repository `pd-multimodal-subtype-discovery`; later work will build on both.

## Done

- Repository documentation scaffolding: `docs/INTRODUCTION.md`, `docs/EXTENDED_INTRODUCTION.md`, this methods document, generated concept figures, and an open issue backlog defining the intended work packages (see [Intended](#intended)).
- **Planned code scaffolding:** `src/` (longitudinal and survival-model utilities) and `tests/` (synthetic tests runnable via `python -m pytest -q`) are **not committed yet**. They are implementation deliverables of the modeling issues, beginning with #12; treat the pytest command as an acceptance command for future code, not as a claim about the current tree.
- **Inherited from `pd-multimodal-subtype-discovery`:** harmonized multi-cohort pipeline, SuStaIn-style EM subtyping with consensus clustering, cross-cohort subtype assignment models (nearest-centroid; ARI and signature-correlation validation metrics), and Terra staging scripts. Its end-to-end semi-synthetic validation recovered 2 planted subtypes with transfer ARI 0.95/1.0, which validates the machinery this repo will consume.
- **Not done:** no real AMP-PD analysis. Real data access is **blocked on the Tier 2 DUA**; all design decisions below are pre-registered here *before* data arrival.

## Intended

Each work package maps to an open issue:

| # | Issue | Planned output |
|---|---|---|
| 1 | Subtype-specific progression trajectory modeling | Mixed-effects trajectory models per subtype for MDS-UPDRS and MoCA; tests of subtype × time interaction. |
| 2 | Trial-stratification simulation and cross-cohort validation | Enrichment simulation (all-comers vs. fast-subtype-enrolled); cohort-held-out validation report. |
| 3 | Subtype-aware progression prediction models | Three configurations — subtype-agnostic baseline, subtype-as-covariate/interaction, per-subtype models — benchmarked head-to-head. |
| 4 | Import subtypes and assemble longitudinal endpoints | Versioned endpoint table: slopes, milestone events (falls, cognitive impairment), censoring indicators. |
| 5 | Results writeup and model release | Paper + openly released prediction tool with calibration report. |

**Dependency:** issues 1–3 and 5 are all gated on issue 4, which is gated on the AMP-PD Tier 2 DUA and on the final subtype assignments from `pd-multimodal-subtype-discovery`.

## Planned decisions and rationale

### Trajectory modeling: mixed-effects vs. landmarking vs. joint models — *partially decided*

**Decision:** primary analysis uses **linear (then nonlinear, if warranted) mixed-effects models** with random intercepts and slopes, fit per subtype and pooled with subtype × time interactions. Rationale: it is the most interpretable, the community standard for PD progression, and directly yields the per-person slopes needed downstream.

**Undecided, with the rule:**

- *Option A — landmarking:* fit prediction models conditional on data up to a "landmark" time (e.g., year 1), predicting the future. Simpler, robust to model misspecification, but discards information and requires re-fitting per landmark.
- *Option B — joint models:* model the longitudinal trajectory and the time-to-event process together, letting them share random effects. Statistically efficient and handles informative dropout, but fragile to fit and hard to validate.
- **Rule:** if dropout is plausibly non-informative (checked by comparing baseline features of completers vs. dropouts), stay with mixed-effects + separate survival models; if dropout correlates with current trajectory (informative), escalate to joint models. Landmarking is the fallback if joint models fail to converge in ≥20% of bootstrap refits.

### Survival endpoints: Cox vs. ML survival — *decided with fallback*

**Decision:** primary endpoint models are **regularized Cox proportional-hazards models** (elastic-net penalty). Rationale: interpretable hazard ratios, mature tooling, direct comparability with the PD literature.

**Proportional-hazards check and fallback:** the Cox model assumes each covariate multiplies risk by a *constant* factor over time. We test this with Schoenfeld-residual tests per covariate. **Rule:** if the global PH test fails at α = 0.05, first refit with time-varying coefficients for the offending covariates; if violations persist or the model becomes uninterpretable, switch the endpoint model to a machine-learning survival method (gradient-boosted survival or random survival forests) that does not assume proportional hazards, and report both.

### Subtype-aware configuration — *decided*

All prediction models are trained in three configurations and compared on identical splits: (i) subtype-agnostic baseline; (ii) subtype as covariate plus subtype × baseline-feature interactions; (iii) fully separate per-subtype models. Rationale: configuration (ii) usually wins when per-subtype sample sizes are modest (partial pooling of information), but only the head-to-head tells us. Nested cross-validation within the discovery cohort; the winner is fixed *before* touching the held-out cohort.

### Enrichment simulation design — *decided*

Simulate 18-month placebo-controlled trials sampling participants from the fitted subtype-specific trajectory distributions (means and variances from the mixed-effects models). Designs: (a) all-comers; (b) enriched for the fastest-progressing subtype; (c) all-comers with subtype-stratified randomization. For each design, compute the sample size needed for 80% power to detect a 30% slowing of progression. Report the N reduction for (b) and (c) relative to (a), with 10,000 simulated trials per design and a fixed seed.

## Parametric vs. non-parametric decision guide

**Parametric methods** assume the data follow a specific shape (e.g., Gaussian residuals, exponentially-distributed-like hazard structure). When the assumption holds they are more powerful and more interpretable; when it fails they can be confidently wrong. **Non-parametric methods** (rank tests, permutation tests, tree-based models) make weaker shape assumptions at the cost of power and interpretability. Our policy: *start parametric, verify the assumption, fall back on evidence — never on vibes.*

```mermaid
flowchart TB
    A[Fit parametric model<br/>e.g. mixed-effects / Cox] --> B{Check assumptions}
    B -->|Mixed models:<br/>residuals ~ normal,<br/>constant variance?| C{Residual check}
    C -->|Pass| D[Report parametric results]
    C -->|Fail| E[Try transform<br/>e.g. log/blom of outcome]
    E -->|Fixed| D
    E -->|Still failing| F[Rank-based or permutation<br/>alternative; robust/sandwich SEs]
    B -->|Cox:<br/>Schoenfeld PH test| G{PH holds?}
    G -->|Yes| D
    G -->|No| H[Time-varying coefficients]
    H -->|Still violated| I[ML survival:<br/>boosted trees / survival forests]
```

**Concrete rules:**

1. *Mixed-effects models:* inspect residual-vs-fitted plots and QQ plots of residuals and random effects. If non-normality or heteroscedasticity is clear, first transform the outcome; if that fails, use bootstrap confidence intervals (percentile, 2,000 resamples at the participant level) and rank-based between-subtype comparisons as the confirmatory analysis.
2. *Cox models:* Schoenfeld test at α = 0.05 (above). Also check linearity of continuous covariates via martingale residuals; non-linear terms get splines before any non-parametric fallback.
3. *All models:* influential-point diagnostics (Cook's distance / DFBETA analogues); any participant driving a headline result alone is flagged in the robustness appendix, never silently dropped.

## Hygiene rules (non-negotiable)

- **Cohort-held-out validation is the gold standard.** The primary claim of this work is cross-cohort generalization: models are tuned only on the discovery cohort(s) and evaluated once on a cohort never used in training or model selection. Internal cross-validation results are reported as secondary and always labeled as optimistic.
- **Participant-level splitting.** All visits of one participant live in exactly one split. Splitting by visit would leak future information into "baseline" and is a disqualifying bug.
- **Imputation decisions.** Missing baseline features: report the missingness pattern first; use multiple imputation by chained equations (m = 20) when data are plausibly missing-at-random; if any feature is >30% missing within a cohort, drop the feature rather than impute it. Imputation models are fit on training data only and applied to validation data unchanged.
- **Pre-registration.** The decisions in this document (endpoints, configurations, PH fallback rule, simulation parameters, α levels) constitute the analysis plan and are committed before Tier 2 data access. Any deviation after seeing real data requires an issue documenting the reason and is labeled a *post-hoc* analysis.
- **Seeds and reproducibility.** Every stochastic procedure takes an explicit seed recorded in the run config; default project seed 20240101. Simulations report seeds per experiment. All figures must be regenerable end-to-end from committed code.
- **Calibration, not just discrimination.** Prediction models report calibration curves and Brier scores alongside C-index/AUROC; a well-ranked but mis-calibrated risk estimate is not releasable.
