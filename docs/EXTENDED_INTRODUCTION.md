# Extended Introduction — PD Progression Prediction & Stratification

> **Series note:** This is **Paper 2 of 3** in the Parkinson's disease (PD) multimodal subtyping series. **It builds on Paper 1** (`pd-multimodal-subtype-discovery`), which delivered a harmonized multi-cohort dataset, SuStaIn-style subtyping, consensus clustering, and cross-cohort subtype assignment. Paper 2 takes Paper 1's subtype labels and harmonized longitudinal data as its inputs. Paper 3 (`pd-blood-transcriptomic-proxy`) will build on both.

**Audience note:** This page assumes **zero background in medicine, biology, or statistics**. Every technical idea — slopes, mixed models, survival analysis, prediction metrics — is first worked out on a tiny made-up example you can check with pencil and paper, then given intuition, then named. For the scientific version, see [INTRODUCTION.md](INTRODUCTION.md); citations like [1] refer to that file's verified reference list.

**Concept figure.** Paper 1's subtypes and harmonized longitudinal data feed two families of models — trajectory models (per-person slopes) and survival models (time to milestones) — compared subtype-aware against subtype-agnostic, validated on held-out cohorts, and finally converted into a trial-enrichment simulation (Mermaid source and regeneration instructions: [figures/concept_figure.md](figures/concept_figure.md)):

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

## The question patients actually ask

Imagine you are 62 years old and a neurologist has just told you that you have Parkinson's disease (PD) — a condition in which brain cells that produce dopamine, a chemical messenger essential for smooth movement, gradually die off. Your first question is unlikely to be "which molecule caused this?" It is almost always some version of: **"How fast will this go? Will I be walking at my daughter's wedding in five years?"**

Today, medicine cannot answer that question. PD is remarkably variable: two people diagnosed on the same day, with nearly identical symptoms, can follow wildly different courses. One may stay active and independent for fifteen years; the other may be falling, hallucinating, and losing memory within three. Existing clinical subtype schemes — groupings like "mild-motor predominant," "intermediate," and "diffuse malignant" — showed that these groups progress at very different average speeds [5,6], but no validated tool exists to predict *an individual's* trajectory at the moment of diagnosis [1].

This paper attacks exactly that problem. Paper 1 of the series found that patients, when you look across many kinds of data at once — movement scores, memory tests, brain scans, spinal-fluid chemistry, genetics — sort into a small number of reproducible *subtypes*, like discovering that "PD" is really a few distinct diseases wearing one name. Paper 2 asks: **do those subtypes predict the future?** If subtype A consistently declines slowly and subtype C declines fast, then telling a new patient their subtype answers their question — and, as we will see, could rescue failing drug trials.

## Trajectories and slopes: everyone has their own line

Progression is measured by repeating standardized clinical scales over years. The main ones here are the **MDS-UPDRS** [2], a point-based examination score where higher means more motor and non-motor burden, and the **MoCA**, a short test where *lower* means worse thinking and memory.

Tiny example. Three patients, each measured once a year:

| Patient | Year 0 | Year 1 | Year 2 | Year 3 |
|---|---|---|---|---|
| a | 10 | 12 | 14 | 16 |
| b | 10 | 14 | 19 | 23 |
| c | 12 | 13 | — | 14 |

Throughout this page, a patient's **slope** means the *endpoint slope*: the change between their first visit and their last visit, divided by the number of years between those visits. It is the simplest quantity you can check by hand, and every slope quoted below is computed that way.

| Patient | Endpoint slope (used on this page) | Least-squares slope |
|---|---|---|
| a | (16 − 10) ÷ 3 = 2.00 | 2.00 |
| b | (23 − 10) ÷ 3 = 4.33 | 4.40 |
| c | (14 − 12) ÷ 3 = 0.67 | 0.64 |

Patient a climbs 2 points every year — a slope of **2.0 points/year**. Patient b climbs faster, about **4.3/year**. Patient c has a missing year 2 and wobbles — her line, fit by eye, rises about **0.7/year**. In this table the two conventions differ by less than 0.07 points a year, so nothing here turns on the choice; the least-squares column is shown because the mixed-effects model in the next section fits a least-squares-style line, and because it is the column a reader who fits a line by hand will compute. Plotting each person's "score vs. time" line and reading off its steepness gives their **slope**, the most natural summary of "how fast am I progressing."

Now the complication that needs a real method: patient c has sparse, noisy data, so her personal line is shaky. Do we trust it fully? The **linear mixed-effects model** is the grown-up answer, and the idea is a compromise you already understand: imagine asking 100 people to draw their personal line. You could (a) force everyone to share one line (clearly wrong — people progress at different speeds) or (b) fit each line completely independently (fragile for people like c). Mixed-effects models do (c): **everyone gets their own line, but all lines are assumed to come from one family** — the model learns the family's average slope *and* how much individual slopes vary around it, and shaky personal lines get gently pulled toward the family average ("partial pooling": trust sparse data less, borrow strength from the crowd). The "random slopes and intercepts" in our methods are the per-person lines; the "fixed effects" are the family averages. This lets us ask the paper's first question: *do Paper 1's subtypes define different families of lines — different average slopes?*

**Notation, as shorthand for the above.** Patient *i*'s slope is written $`\beta_i = \beta + b_i`$: the family average $`\beta`$ plus a personal deviation $`b_i`$ drawn from a bell curve centered at zero. Nothing more than "own speed + family average."

```mermaid
flowchart LR
    subgraph One patient
    V1[Visit 1<br/>MDS-UPDRS 12] --> V2[Visit 2<br/>17] --> V3[Visit 3<br/>21] --> V4[Visit 4<br/>28]
    end
    V4 --> S[Slope ≈ 5.3 points/year<br/>per-person line]
    S --> F[Family of lines:<br/>population mean slope<br/>+ individual deviations]
    F --> Q{Do Paper 1 subtypes<br/>have different mean slopes?}
```

Here the four visits are 12, 17, 21 and 28, so the endpoint slope is (28 − 12) ÷ 3 = 5.3. The least-squares line through the same four visits has slope 5.2, very close to it. The mixed-effects model in the next section fits a line of that second kind, and is what you would actually use once the visits are noisy and a year is missing.

## Survival analysis: statistics for half-finished stories

Slopes capture gradual change, but some of the most meaningful outcomes are *events*: first fall, onset of dementia, starting levodopa (the main symptom-relieving drug). For these we ask "how long until the milestone?" — and hit an awkward fact called **censoring**, which a tiny table makes concrete. Study lasts 4 years; event of interest is "first fall":

| Patient | What happened | What we know |
|---|---|---|
| a | fell in year 2 | time-to-fall = 2 |
| b | fell in year 4 | time-to-fall = 4 |
| c | moved away in year 1, never heard from again | time-to-fall > 1 |
| d | study ended, never fell | time-to-fall > 4 |

Patients c and d are **half-finished stories**. Deleting them wastes information and biases everything (the completers are disproportionately fast progressors); pretending they fell at their last visit is just false. **Survival analysis** keeps them with exactly the right partial credit: "survived fall-free at least this long, no more."

The workhorse is the **Cox proportional-hazards model**. Build intuition from the table: at each moment, among patients still fall-free and still in the study ("at risk"), some fall. The hazard is that momentary risk, and the Cox model estimates how each factor *multiplies* it: "subtype C patients fall at 2.1× the momentary rate of subtype A patients, at every point in time" — a **hazard ratio** of 2.1. Everyone shares one common risk clock; your features speed your personal clock up or down. That's all $`h(t) = h_0(t) \cdot \exp(X\beta)`$ says.

How do we score such a model? Rank by hand. A pair of patients is **comparable** when we can tell who would have fallen first, which requires the *earlier* of the two times to belong to someone who actually fell — a censored patient is "still fine at their last contact", so if that patient left before the other one fell, the order is unknown. Working through the table: (a,b) is comparable, because a fell at 2 and b fell at 4; (a,d) is comparable, because a fell at 2 while d was still fall-free at 4; and (b,d) is comparable, because b fell in year 4 and d was censored when the study ended at the end of year 4 — the same recorded time, and the usual convention is that an event precedes censoring observed at the same time, so b is the earlier faller. The other three pairs are not comparable: in both (a,c) and (b,c) the earlier time is c's censoring at year 1, so c's status leaves the order unknown, and (c,d) compares two censored patients. So there are **3 usable pairs**. If the model's risk scores put the earlier faller higher in all 3, its **concordance index (C-index)** is 3/3 = 1.0; random ranking scores ≈ 0.5. The C-index is literally "fraction of comparable pairs ranked correctly" — no prerequisites.

```mermaid
sequenceDiagram
    participant P1 as Patient a (event year 2)
    participant P2 as Patient c (left year 1)
    participant S as Study clock
    S->>P1: enroll
    S->>P2: enroll
    S->>P2: year 1: moves away (censored)
    Note over P2: half-finished story:<br/>"fall-free at least 1 year"
    S->>P1: year 2: first fall (event ✓)
    S->>S: year 4: study ends
    Note over S: Cox model uses both patients<br/>with correct partial credit
```

## Prediction, honestly: does the subtype label add anything?

The paper's second question is a bake-off. Train models to predict each patient's slope (or their milestone risk) from baseline data in three configurations:

1. **Subtype-agnostic**: baseline clinical + imaging + CSF features only.
2. **Subtype-aware (interaction)**: the same features *plus* the Paper 1 subtype label, allowing different feature effects per subtype.
3. **Per-subtype models**: a separate little model trained inside each subtype.

The concrete comparison: on patients the training never saw, how far are predicted slopes from realized slopes? (A natural score is the typical size of the error — the same "gap measured in units of spread" logic as effect sizes elsewhere in the series.) If configuration 2 or 3 beats 1 on *held-out cohorts* — patients from a different study entirely — the subtypes carry real prognostic signal. If not, they were statistically convenient but clinically empty. Both gradient-boosted trees (a committee of simple decision rules that each correct the previous rule's mistakes) and regularized Cox models are tried, with all tuning done inside the training cohort only, so no choice ever peeks at the test patients.

## Clinical-trial enrichment: the fertilizer-on-concrete problem

Here is why this matters beyond one patient's question. A disease-modifying drug trial tests whether a new drug *slows* progression: half the participants get the drug, half get placebo, and we compare how much each group's MDS-UPDRS worsens over 18 months.

Now imagine the trial enrolls a random mix of fast and slow progressors. The slow progressors barely change in 18 months — in them, drug and placebo look identical because there is nothing to slow down. Analogy: **you are testing a fertilizer, but your test field is half soil, half concrete.** Even a good fertilizer shows a weak average effect across the whole field, and you wrongly conclude it does not work. Many PD trials are suspected to have failed for exactly this reason: not because the drug failed, but because *enrollment* mixed concrete with soil [1].

**Enrichment** is the fix: preferentially enroll participants predicted to progress fast (all soil, no concrete), so a true slowing effect becomes visible with far fewer participants. **Stratification** is the milder version: enroll everyone, but randomize and analyze within prognostic subgroups so fast and slow progressors are balanced between the drug and placebo arms. Paper 2 tests whether Paper 1's subtypes are good enough at predicting progression to serve as the soil detector — and quantifies the payoff with a simulation: using the observed subtype-specific progression rates and variances, how many fewer participants does an enriched trial need at the same statistical power?

```mermaid
flowchart TB
    A[Recruit N patients] --> B{Enroll all-comers?}
    B -->|Yes: mixed field| C[Fast + slow progressors<br/>pooled]
    B -->|No: enrich for<br/>fast-progressing subtype| D[Predicted fast progressors only]
    C --> E[Treatment effect diluted<br/>→ need huge N]
    D --> F[Effect concentrated<br/>→ smaller N, shorter trial]
    F --> G[Quantify N reduction<br/>via simulation]
```

## Series position

```mermaid
flowchart LR
    P1[Paper 1<br/>pd-multimodal-subtype-discovery<br/>harmonization · SuStaIn-style subtyping<br/>consensus clustering · cross-cohort assignment] --> P2[Paper 2 — THIS REPO<br/>pd-progression-prediction-stratification<br/>subtype-specific trajectories<br/>survival models · trial enrichment]
    P2 --> P3[Paper 3<br/>pd-blood-transcriptomic-proxy<br/>blood RNA-seq proxy for subtypes]
    D[Semi-synthetic validation in Paper 1:<br/>2 subtypes recovered,<br/>transfer ARI 0.95 / 1.0] -.-> P1
    R[Real AMP-PD data:<br/>awaiting Tier 2 DUA] -.-> P2
```

## What success looks like

Paper 2 succeeds if three things hold. First, the Paper 1 subtypes show **statistically distinct progression curves** — different families of lines — on MDS-UPDRS and MoCA, echoing the progression differences seen in simpler clinical subtype schemes [5,6]. Second, **subtype-aware prediction beats subtype-agnostic baselines** on cohorts the models never trained on. Third, the **enrichment simulation shows a concrete payoff**: a measurable reduction in required sample size at fixed power when trials enroll the fast-progressing subtype.

Everything is currently validated only on semi-synthetic data from Paper 1's pipeline; the real AMP-PD analyses — spanning PPMI [3,4], PDBP, BioFIND, and LCC on the AMP-PD platform [8] — await Tier 2 data-use-agreement (DUA) approval. The code, the plans, and the decision rules in `docs/METHODS.md` are written now precisely so that no analytical choice can be retrofitted to the data once access arrives.

## References

1. Tolosa E, Garrido A, Scholz SW, Poewe W. Challenges in the diagnosis of Parkinson's disease. *Lancet Neurology*. 2021;20(5):385–397. doi:10.1016/S1474-4422(21)00030-2.
2. Goetz CG, Tilley BC, Shaftman SR, et al. Movement Disorder Society-sponsored revision of the Unified Parkinson's Disease Rating Scale (MDS-UPDRS): scale presentation and clinimetric testing results. *Movement Disorders*. 2008;23(15):2129–2170. doi:10.1002/mds.22340.
3. Marek K, Jennings D, Lasch S, et al. The Parkinson Progression Markers Initiative (PPMI). *Progress in Neurobiology*. 2011;95(4):629–635. doi:10.1016/j.pneurobio.2011.09.005.
4. Marek K, Chowdhury S, Siderowf A, et al. The Parkinson's Progression Markers Initiative (PPMI) — establishing a PD biomarker cohort. *Annals of Clinical and Translational Neurology*. 2018;5(12):1460–1477. doi:10.1002/acn3.644.
5. Fereshtehnejad SM, Romenets SR, Anang JBM, Latreille V, Gagnon JF, Postuma RB. New clinical subtypes of Parkinson disease and their longitudinal progression: a prospective cohort comparison with other phenotypes. *JAMA Neurology*. 2015;72(8):863–873. doi:10.1001/jamaneurol.2015.0703. PMID: 26076039.
6. Fereshtehnejad SM, Zeighami Y, Dagher A, Postuma RB. Clinical criteria for subtyping Parkinson's disease: biomarkers and longitudinal progression. *Brain*. 2017;140(7):1959–1976. doi:10.1093/brain/awx118. PMID: 28549077.
7. Young AL, Marinescu RV, Oxtoby NP, et al. Uncovering the heterogeneity and temporal complexity of neurodegenerative diseases with Subtype and Stage Inference. *Nature Communications*. 2018;9:4273. doi:10.1038/s41467-018-05892-0.
8. Iwaki H, Leonard HL, Makarious MB, et al.; AMP PD Whole Genome Sequencing Working Group; AMP PD Consortium. Accelerating Medicines Partnership: Parkinson's Disease. Genetic Resource. *Movement Disorders*. 2021;36(8):1795–1804. doi:10.1002/mds.28549. PMID: 33960523.
9. Nalls MA, Blauwendraat C, Vallerga CL, et al. Identification of novel risk loci, causal insights, and heritable risk for Parkinson's disease: a meta-analysis of genome-wide association studies. *Lancet Neurology*. 2019;18(12):1091–1102. doi:10.1016/S1474-4422(19)30320-5. PMID: 31701892.
10. Craig DW, Hutchins E, Violich I, et al. RNA sequencing of whole blood reveals early alterations in immune cells and gene expression in Parkinson's disease. *Nature Aging*. 2021;1(8):734–747. doi:10.1038/s43587-021-00088-6. PMID: 37117765.
