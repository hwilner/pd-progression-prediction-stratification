# Introduction — PD Progression Prediction & Stratification

**Series note:** This is **Paper 2 of 3** in the PD multimodal subtyping series. **It builds directly on Paper 1** (`pd-multimodal-subtype-discovery`), which provides the validated multimodal subtypes and cross-cohort assignment models used here for longitudinal progression prediction.

## Background

Prognostic prediction in PD is poor at the individual level, and clinical trials suffer from enrolling heterogeneous progressors. If the Paper 1 subtypes capture genuine disease biology, they should stratify progression trajectories and improve individual-level prediction of MDS-UPDRS decline and milestone events (e.g., cognitive impairment).

## Research questions

1. Do Paper 1 subtypes differ significantly in longitudinal progression trajectories?
2. Do subtype-aware models predict individual progression better than subtype-agnostic baselines?
3. Does stratification generalize across AMP-PD cohorts?

## Data

| Dataset | Size | Content | Access |
| --- | --- | --- | --- |
| AMP-PD Tier 2 longitudinal | ~4,000+ participants | Longitudinal MDS-UPDRS, MoCA, imaging | DUA via Terra |
| Paper 1 subtype assignments | all participants | subtype labels + assignment models | Internal |

## Methods

- Mixed-effects trajectory modeling per subtype.
- Subtype-aware survival/ML models for progression endpoints, cross-validated across cohorts.

## Expected contributions

- A validated subtype-aware progression prediction tool — the clinical-trial stratification payoff of the series.
- Open models and benchmark results.

## Scope and boundary

- Prediction/stratification only; no molecular proxy work (Paper 3).
- Endpoints limited to standard AMP-PD clinical scales.
