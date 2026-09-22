# Concept figure — PD Progression Prediction & Stratification

**Caption:** From subtypes to prognoses to better trials. Paper 1's validated subtype assignments plus harmonized longitudinal data feed two model families — trajectory (mixed-effects) models that estimate each patient's progression slope, and survival (Cox) models that estimate time to clinical milestones with correct handling of censored follow-up. Subtype-aware models are benchmarked against subtype-agnostic baselines, validated on held-out cohorts, and finally converted into a trial-enrichment simulation that quantifies how much smaller a disease-modification trial could be when enrolling predicted fast progressors.

```mermaid
flowchart LR
    A["Paper 1 subtypes +<br/>harmonized longitudinal data"] --> T["Trajectory models<br/>per-patient slopes"]
    A --> S["Survival models<br/>time to milestones"]
    T & S --> C{"Subtype-aware vs<br/>subtype-agnostic"}
    C --> V["Cross-cohort<br/>validation"]
    V --> E["Trial enrichment simulation<br/>fewer participants needed"]
```

*A rendered PNG concept figure was generated for this repository; because binary assets cannot be committed through the tooling used for this update, this file carries the faithful Mermaid source of the same diagram.*
