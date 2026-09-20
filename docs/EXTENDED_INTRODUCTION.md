# Extended Introduction — PD Progression Prediction & Stratification

> **Series note:** This is **Paper 2 of 3** in the Parkinson's disease (PD) multimodal subtyping series. **It builds on Paper 1** (`pd-multimodal-subtype-discovery`), which delivered a harmonized multi-cohort dataset, SuStaIn-style EM subtyping, consensus clustering, and cross-cohort subtype assignment (nearest-centroid, validated with ARI/signature-correlation metrics on semi-synthetic data). Paper 2 takes Paper 1's subtype labels and harmonized longitudinal data as its inputs. Paper 3 (`pd-blood-transcriptomic-proxy`) will build on both.
>
> **Audience note:** This introduction assumes **zero medical or biology background**. Every clinical term is explained when first used.

## The question patients actually ask

Imagine you are 62 years old and a neurologist has just told you that you have Parkinson's disease (PD) — a condition in which brain cells that produce dopamine, a chemical messenger essential for smooth movement, gradually die off. Your first question is unlikely to be "which molecule caused this?" It is almost always some version of: **"How fast will this go? Will I be walking at my daughter's wedding in five years?"**

Today, medicine cannot answer that question. PD is remarkably variable: two people diagnosed on the same day, with nearly identical symptoms, can follow wildly different courses. One may stay active and independent for fifteen years; the other may be falling, hallucinating, and losing memory within three. Existing clinical subtype schemes — groupings like "mild-motor predominant," "intermediate," and "diffuse malignant" — showed that these groups progress at very different average speeds [5,6], but no validated tool exists to predict *an individual's* trajectory at the moment of diagnosis [1].

This paper (Paper 2) attacks exactly that problem. Paper 1 of the series found that patients, when you look across many kinds of data at once — movement scores, memory tests, brain scans, spinal-fluid chemistry, genetics — sort into a small number of reproducible *subtypes*, like discovering that "PD" is really three distinct diseases wearing one name. Paper 2 asks: **do those subtypes predict the future?** If subtype A consistently declines slowly and subtype C declines fast, then telling a new patient their subtype answers their question — and, as we will see, could rescue failing drug trials.

## Trajectories and slopes: everyone has their own line

Progression is measured by repeating standardized clinical scales over years. The main ones here are the **MDS-UPDRS** [2], a point-based examination score where higher means more motor and non-motor burden, and the **MoCA**, a short test where *lower* means worse thinking and memory. If you plot one patient's MDS-UPDRS score against time, you get a jagged line that trends upward — their *trajectory*. The steepness of that line is their *slope* (points per year), the single most natural summary of "how fast am I progressing."

The standard statistical tool for this is the **linear mixed-effects model**. The name is intimidating; the idea is not. Imagine asking 100 people to draw their personal "score vs. time" line. A naïve approach would be either (a) force everyone to share one line (clearly wrong — people progress at different speeds) or (b) fit each person's line completely independently (fragile — someone with only two visits gets a meaningless line). Mixed-effects models do something smarter: **everyone gets their own line, but all the lines are assumed to come from one family**. The model learns the family's average slope *and* how much individual slopes vary around that average. A patient with sparse, noisy data gets their line gently pulled toward the family average — a compromise called "partial pooling." The "random slopes and intercepts" you will see in our methods are just the per-person line; the "fixed effects" are the family averages. This matters for us because it lets us ask: *do Paper 1 subtypes define different families of lines?* — formally, does subtype membership shift the average slope?

**Key formula — mixed-effects slope:** the slope of patient *i*'s trajectory is the population average slope plus that patient's personal deviation: *β_i = β + b_i*, with *b_i* drawn from a distribution centered at zero. In one sentence: *each person gets their own speed, but speeds are estimated as if they come from a common bell curve.* (Plain-English explainer: [StatQuest — Linear Mixed Effects Models](https://www.youtube.com/results?search_query=statquest+linear+mixed+effects+models).)

```mermaid
flowchart LR
    subgraph One patient
    V1[Visit 1<br/>MDS-UPDRS 12] --> V2[Visit 2<br/>17] --> V3[Visit 3<br/>21] --> V4[Visit 4<br/>28]
    end
    V4 --> S[Slope ≈ 5.3 points/year<br/>per-person line]
    S --> F[Family of lines:<br/>population mean slope<br/>+ individual deviations]
    F --> Q{Do Paper 1 subtypes<br/>have different mean slopes?}
```

## Clinical-trial enrichment: the fertilizer-on-concrete problem

Here is why this matters beyond one patient's question. A disease-modifying drug trial — an experiment testing whether a new drug *slows* progression — works by measuring change over time: give half the participants the drug, half a placebo, and compare how much each group's MDS-UPDRS worsens over 18 months.

Now imagine the trial enrolls a random mix of fast and slow progressors. The slow progressors barely change in 18 months — in them, drug and placebo look identical because there is nothing to slow down. They dilute the measured treatment effect the way dead pixels dilute a photo. Analogy: **you are testing a fertilizer, but your test field is half soil, half concrete.** Even a good fertilizer shows a weak average effect across the whole field, and you conclude — wrongly — that it does not work. Many PD trials are suspected to have failed for exactly this reason: not because the drug failed, but because the *enrollment* mixed concrete with soil [1].

**Enrichment** is the fix: preferentially enroll participants predicted to progress fast (all soil, no concrete), so any true slowing effect becomes visible with far fewer participants. **Stratification** is the milder version: enroll everyone, but randomize and analyze within prognostic subgroups so fast and slow progressors are balanced between drug and placebo arms. Paper 2 tests whether Paper 1's subtypes are good enough at predicting progression to serve as the soil detector. We quantify the payoff with a simulation: using observed subtype-specific progression rates and variances, how many fewer participants does an enriched trial need to reach the same statistical power?

```mermaid
flowchart TB
    A[Recruit N patients] --> B{Enroll all-comers?}
    B -->|Yes: mixed field| C[Fast + slow progressors<br/>pooled]
    B -->|No: enrich for<br/>fast-progressing subtype| D[Predicted fast progressors only]
    C --> E[Treatment effect diluted<br/>→ need huge N]
    D --> F[Effect concentrated<br/>→ smaller N, shorter trial]
    F --> G[Quantify N reduction<br/>via simulation]
```

## Survival analysis: statistics for half-finished stories

Slopes capture gradual change, but some of the most meaningful outcomes are *events*: first fall, onset of dementia, starting levodopa (the main symptom-relieving drug), nursing-home placement. For these we use **survival analysis** — also called time-to-event analysis — which asks "how long until the milestone?"

Survival analysis exists because of one awkward fact: **censoring**. A study runs 5 years. Some patients reach the milestone in year 2; many others simply haven't reached it when the study ends — or they moved away in year 3 and we never learn what happened. Each of those is a *half-finished story*: we don't know the time-to-event, but we do know it is *longer than 3 (or 5) years*. Throwing these patients away wastes information and biases results (the ones remaining are disproportionately slow progressors). Pretending the event happened at the last visit is also wrong. Survival analysis keeps the half-finished stories in the analysis and gives them exactly the right partial credit: they contribute "survived at least this long" and nothing more.

The workhorse is the **Cox proportional-hazards model**, which estimates how each factor (e.g., subtype) multiplies the instantaneous risk of the event at any moment — the **hazard**. Its headline output is a hazard ratio: "subtype C has 2.1× the hazard of dementia onset of subtype A." To judge how well a model *ranks* patients by risk we use the **concordance index (C-index)**: pick any two patients where one had the event earlier; did the model rank that patient as higher-risk? The C-index is the fraction of pairs it gets right — 0.5 is coin-flipping, 1.0 is perfect.

**Key formula — hazard and C-index:** the hazard is *h(t) = h₀(t) · exp(Xβ)* — a shared baseline risk over time, multiplied up or down by each patient's covariates. In one sentence: *everyone shares a common clock of risk, and your features speed your personal clock up or slow it down.* The C-index then asks: *across all comparable patient pairs, how often does the model put them in the right order?* (Intuition: [StatQuest — Survival Analysis / Cox models](https://www.youtube.com/results?search_query=statquest+survival+analysis+cox+model), [Seeing Theory](https://seeing-theory.brown.edu/).)

```mermaid
sequenceDiagram
    participant P1 as Patient 1 (fast)
    participant P2 as Patient 2 (slow)
    participant S as Study clock
    S->>P1: enroll
    S->>P2: enroll
    S->>P1: year 2: first fall (event ✓)
    S->>P2: year 3: moves away (censored —
    Note over P2: story half-finished:<br/>"survived at least 3 years"
    S->>S: year 5: study ends
    Note over S: Cox model uses both patients<br/>with correct partial credit
```

## Series position

```mermaid
flowchart LR
    P1[Paper 1<br/>pd-multimodal-subtype-discovery<br/>harmonization · SuStaIn-style EM subtyping<br/>consensus clustering · cross-cohort assignment] --> P2[Paper 2 — THIS REPO<br/>pd-progression-prediction-stratification<br/>subtype-specific trajectories<br/>survival models · trial enrichment]
    P2 --> P3[Paper 3<br/>pd-blood-transcriptomic-proxy<br/>blood RNA-seq proxy for subtypes]
    D[Semi-synthetic validation in Paper 1:<br/>2 subtypes recovered,<br/>transfer ARI 0.95 / 1.0] -.-> P1
    R[Real AMP-PD data:<br/>awaiting Tier 2 DUA] -.-> P2
```

## What success looks like

Paper 2 succeeds if three things hold. First, the Paper 1 subtypes show **statistically distinct progression curves** — different families of lines — on MDS-UPDRS and MoCA, echoing the progression differences seen in simpler clinical subtype schemes [5,6]. Second, **subtype-aware prediction beats subtype-agnostic baselines**: models that know the subtype predict individual slopes and time-to-milestone better than models that don't, validated on a cohort the model never trained on. Third, the **enrichment simulation shows a concrete payoff**: a measurable reduction in required sample size at fixed power when trials enroll the fast-progressing subtype.

Everything is currently validated only on semi-synthetic data from Paper 1's pipeline; the real AMP-PD analyses — spanning PPMI [3,4], PDBP, BioFIND, and LCC on the AMP-PD platform [8] — await Tier 2 data-use-agreement (DUA) approval. The code, the plans, and the decision rules in `docs/METHODS.md` are written now precisely so that no analytical choice can be retrofitted to the data once access arrives.

## References

References are shared with `docs/INTRODUCTION.md` (verified list; no citations beyond it):

1. Tolosa E, Garrido A, Scholz SW, Poewe W. Challenges in the diagnosis of Parkinson's disease. *Lancet Neurology*. 2021;20(5):385–397. doi:10.1016/S1474-4422(21)00030-2.
2. Goetz CG, Tilley BC, Shaftman SR, et al. Movement Disorder Society-sponsored revision of the Unified Parkinson's Disease Rating Scale (MDS-UPDRS). *Movement Disorders*. 2008;23(15):2129–2170. doi:10.1002/mds.22340.
3. Marek K, Jennings D, Lasch S, et al. The Parkinson Progression Markers Initiative (PPMI). *Progress in Neurobiology*. 2011;95(4):629–635. doi:10.1016/j.pneurobio.2011.09.005.
4. Marek K, Chowdhury S, Siderowf A, et al. The Parkinson's Progression Markers Initiative (PPMI) — establishing a PD biomarker cohort. *Annals of Clinical and Translational Neurology*. 2018;5(12):1460–1477. doi:10.1002/acn3.644.
5. Fereshtehnejad SM, et al. New clinical subtypes of Parkinson disease and their longitudinal progression. *JAMA Neurology*. 2015;72(8):863–873. doi:10.1001/jamaneurol.2015.0703.
6. Fereshtehnejad SM, Zeighami Y, Dagher A, Postuma RB. Clinical criteria for subtyping Parkinson's disease: biomarkers and longitudinal progression. *Brain*. 2017;140(7):1959–1976. doi:10.1093/brain/awx118.
7. Young AL, et al. Uncovering the heterogeneity and temporal complexity of neurodegenerative diseases with Subtype and Stage Inference. *Nature Communications*. 2018;9:4273. doi:10.1038/s41467-018-05892-0.
8. Iwaki H, et al. Accelerating Medicines Partnership: Parkinson's Disease. Genetic Resource. *Movement Disorders*. 2021;36(8):1795–1804. doi:10.1002/mds.28549.
9. Nalls MA, et al. Identification of novel risk loci, causal insights, and heritable risk for Parkinson's disease. *Lancet Neurology*. 2019;18(12):1091–1102. doi:10.1016/S1474-4422(19)30320-5.
10. Craig DW, et al. RNA sequencing of whole blood reveals early alterations in immune cells and gene expression in Parkinson's disease. *Nature Aging*. 2021;1(8):734–747. doi:10.1038/s43587-021-00088-6.
