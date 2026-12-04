# Introduction — PD Progression Prediction & Stratification

**Note:** This repository builds directly on the companion repository `pd-multimodal-subtype-discovery`, which provides the validated multimodal subtypes and cross-cohort assignment models used here for longitudinal progression prediction.

## Concept figure

The pipeline in one picture — Paper 1's subtypes and harmonized longitudinal data feed trajectory and survival models, which are compared subtype-aware vs. subtype-agnostic, validated across cohorts, and converted into a trial-enrichment simulation (Mermaid source and regeneration instructions: [figures/concept_figure.md](figures/concept_figure.md)):

![Concept figure: Paper 1 subtypes and harmonized longitudinal data feed trajectory and survival models, which are compared subtype-aware against subtype-agnostic, validated on held-out cohorts, and converted into a trial-enrichment simulation](figures/01-concept-schematic.svg)

*Concept figure: Paper 1 subtypes and harmonized longitudinal data feed trajectory and survival models, which are compared subtype-aware against subtype-agnostic, validated on held-out cohorts, and converted into a trial-enrichment simulation. (Editable Mermaid source: [figures/concept_figure.md](figures/concept_figure.md); regenerated from committed code by `tools/render_concept_figure.py`.)*

## Background

Parkinson's disease (PD) is clinically and biologically heterogeneous, and this heterogeneity is nowhere more consequential than in prognosis and trial design. Patients diagnosed with the same cardinal motor syndrome vary enormously in how quickly they accrue disability: some retain near-normal function for years, while others reach falls, hallucinations, and dementia within a few years [1]. The disease is defined pathologically by nigrostriatal dopamine-neuron loss and alpha-synuclein aggregation, and distinct patterns of alpha-synuclein spread are thought to underlie distinct disease courses — but at enrollment, clinicians currently have no validated tool to predict an individual's trajectory [1].

Progression is conventionally measured with the MDS-UPDRS [2] for motor and non-motor burden and the MoCA for cognition, with imaging (DaTscan, MRI) and CSF analytes providing objective markers of dopaminergic and molecular pathology [3,4]. Prognostic prediction at the individual level remains poor, and this failure has a direct cost: clinical trials of candidate disease-modifying therapies enroll heterogeneous progressors, so a large fraction of participants contributes little informative change on endpoints, inflating required sample sizes and masking true treatment effects. Enrichment and stratification — enrolling participants likely to progress, and adjusting for prognostic subgroups — are recognized as among the most tractable levers for improving trial efficiency [1].

The subtyping literature suggests a path forward. Clinical subtypes defined by composite motor and non-motor severity — mild-motor predominant, intermediate, and diffuse malignant — differ markedly in longitudinal progression [5] and in underlying imaging and CSF biomarker profiles [6]. Disease-course subtyping methods such as SuStaIn can extract subtypes together with their within-subtype progression sequences from cross-sectional data [7]. The companion repository `pd-multimodal-subtype-discovery` delivered multimodal, cross-cohort-reproducible PD subtypes discovered in AMP-PD — the integrated platform harmonizing PPMI, PDBP, BioFIND, and LCC with clinical, imaging, CSF, genomic, and transcriptomic data for thousands of participants [3,4,8]. If those subtypes capture genuine disease biology rather than statistical convenience, they should do more than cluster baseline data: they should stratify future progression, improve individual-level prediction, and enable trial enrichment. This repository tests exactly that proposition.

## Prior work and gap

Prior prognostic modeling in PD has largely been subtype-agnostic: single models fit to pooled cohorts using baseline clinical and biomarker features to predict MDS-UPDRS change or milestone events. These models explain a modest fraction of outcome variance. Clinical subtype schemes [5,6] showed that simple baseline groupings carry prognostic signal, but those schemes were derived on single cohorts, used few modalities, and were never combined with modern machine-learning outcome models. SuStaIn-style disease-course subtypes [7] explicitly encode trajectory information, yet their prognostic value in PD — and their payoff for trial enrichment — has not been systematically quantified across independent cohorts. The gap: **no validated, subtype-aware progression prediction framework for PD, benchmarked against subtype-agnostic baselines and tested for cross-cohort generalization**.

## Research questions

1. Do the upstream multimodal subtypes differ significantly in longitudinal trajectories of MDS-UPDRS, MoCA, and milestone events?
2. Do subtype-aware prediction models (separate models per subtype, or subtype as an interaction/stratification feature) predict individual progression better than subtype-agnostic baselines?
3. Does subtype-aware stratification generalize across AMP-PD cohorts, and how much could it reduce required trial sample sizes in a simulated enrichment design?

## Data

| Dataset | Size | Content | Access |
| --- | --- | --- | --- |
| AMP-PD Tier 2 longitudinal — PPMI | largest subset | Longitudinal MDS-UPDRS, MoCA, MRI, DaTscan, CSF | DUA via Terra |
| AMP-PD Tier 2 longitudinal — PDBP / BioFIND / LCC | ~1,700+ participants | Longitudinal clinical + imaging | DUA via Terra |
| Companion subtype assignments | all participants | Subtype labels, stages, assignment models | Internal (`pd-multimodal-subtype-discovery`) |
| Genomics (WGS) | most participants | Risk variants, polygenic risk scores [9] | DUA via Terra |

## Methods

**Trajectory analysis.** Linear and nonlinear mixed-effects models are fit per subtype for longitudinal MDS-UPDRS (parts I–III) and MoCA, with random slopes and cohort covariates, to test whether subtypes define statistically distinct progression curves.

**Subtype-aware prediction.** We train outcome models for progression endpoints — rate of MDS-UPDRS change, time to clinically meaningful milestones (e.g., cognitive impairment, falls) — in three configurations: subtype-agnostic baseline, subtype as a covariate/interaction, and per-subtype models. Gradient-boosted trees and regularized Cox models are evaluated with nested cross-validation within the discovery cohort and external validation in held-out cohorts, against the baseline only. Baseline feature sets follow the companion repository's harmonized clinical/imaging/CSF features [3,4,8].

**Trial-enrichment simulation.** Using observed subtype-specific progression rates and variances, we simulate hypothetical disease-modification trials that (i) enroll all-comers versus (ii) enrich for fast-progressing subtypes, estimating the sample size or trial duration reduction at fixed power.

## Expected contributions

1. A validated, openly released subtype-aware progression prediction tool for PD — the clinical-trial stratification payoff of this work.
2. Quantified evidence on whether the upstream multimodal subtypes add prognostic value beyond standard baseline clinical and biomarker features.
3. A reproducible trial-enrichment simulation framework with open code and benchmark results.

## Scope and boundary

- Prediction and stratification only; no molecular proxy development (that is later work, using blood RNA-seq [10]).
- Endpoints are restricted to standard AMP-PD clinical scales and milestone definitions; no novel digital or sensor endpoints.
- Models are research tools for retrospective/simulated use; no prospective clinical deployment or treatment recommendations.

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
