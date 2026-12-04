# Concept figure — PD Progression Prediction & Stratification

**Caption:** From subtypes to prognoses to better trials. The validated subtype assignments from `pd-multimodal-subtype-discovery`, plus harmonized longitudinal data, feed two model families — trajectory (mixed-effects) models that estimate each patient's progression slope, and survival (Cox) models that estimate time to clinical milestones with correct handling of censored follow-up. Subtype-aware models are benchmarked against subtype-agnostic baselines, validated on held-out cohorts, and finally converted into a trial-enrichment simulation that quantifies how much smaller a disease-modifying trial could be when enrolling predicted fast progressors.

```mermaid
flowchart LR
    A["Paper 1 subtypes +<br/>harmonized longitudinal data"]
    T["Trajectory models<br/>per-patient slopes"]
    S["Survival models<br/>time to milestones"]
    C{"Subtype-aware vs<br/>subtype-agnostic"}
    V["Cross-cohort<br/>validation"]
    E["Trial enrichment simulation<br/>fewer participants needed"]
    A --> T
    A --> S
    T --> C
    S --> C
    C --> V
    V --> E
```

**Rendered figure:** ![Concept pipeline](01-concept-schematic.svg)

## Where the figure comes from

The rendered figure and the Mermaid source above are both generated from a single table of nodes and edges in `tools/render_concept_figure.py`, so the picture and its editable source cannot drift apart. The renderer uses only the Python standard library and produces the same bytes on every run.

Regenerate the figure after editing the pipeline:

```bash
python tools/render_concept_figure.py
```

Verify that the tracked figure and both Mermaid copies still match that table:

```bash
python tools/render_concept_figure.py --check
```

The check exits non-zero when the tracked figure differs from a fresh rendering, or when the Mermaid source in this file or in `docs/EXTENDED_INTRODUCTION.md` differs from the canonical pipeline. Continuous integration runs it on every push, which is how the repository keeps the pre-registered rule in `docs/METHODS.md` — "All figures must be regenerable end-to-end from committed code" — enforceable rather than aspirational.
