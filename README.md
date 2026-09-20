# PD Progression Prediction and Stratification (Paper 2)

This independent research repository plans and tracks longitudinal progression prediction per Paper 1 subtype and the evaluation of subtype-based clinical-trial stratification. It provides survival-analysis utilities for transparent review and extension.

## Series position

This is **Paper 2** of the Parkinson's multimodal series (3 papers). **It builds on Paper 1** (`pd-multimodal-subtype-discovery`): subtype assignments and the harmonized longitudinal dataset are its inputs.

## Research plan

| Planned work | Expected outcome |
|---|---|
| Longitudinal motor/cognitive decline modeling per subtype | Subtype-specific progression curves. |
| Survival/time-to-milestone models | Prediction performance with calibration. |
| Trial-stratification utility simulation (sample-size / heterogeneity reduction) | Quantified stratification benefit. |
| External validation in incident-PD data where available | Transportability report. |

**Current status:** planning stage; blocked on Paper 1 subtypes.

## What is included

| Path | Contents |
|---|---|
| `src/` | Longitudinal and survival-model utilities. |
| `tests/` | Synthetic tests. |
| `docs/` | Research status, methods scope, and contribution guidance. |

## Use and validation

```bash
python -m pytest -q
```

## Keywords

Parkinson's disease, progression, survival analysis, clinical trials, stratification, reproducible research.

## Documentation

- [Introduction for new readers](docs/INTRODUCTION.md)
- [Extended introduction (no background assumed)](docs/EXTENDED_INTRODUCTION.md)
- [Methods, decisions, and hygiene rules](docs/METHODS.md)
