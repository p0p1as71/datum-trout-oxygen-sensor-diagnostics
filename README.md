# DATUM LAB — Dissolved oxygen sensor diagnostics in freshwater aquaculture (L04)

## Illustrated preprint v0.2.3 · 2026-12-18

[English PDF](manuscript/DATUM_L04_Article_EN_v0.2.3.pdf) · [PDF español](manuscript/DATUM_L04_Article_ES_v0.2.3.pdf) · [Suplemento / Supplement](manuscript/DATUM_L04_Supplement_ES_EN_v0.2.3.pdf)

Separate language editions. Exploratory, without field validation or peer review. Earlier editions below.

[Castellano](README.es.md)

**Author:** Ricardo Rubio Albacete · DATUM LAB · [ORCID](https://orcid.org/0009-0000-2425-584X)

## Exploratory preprint v0.2.1 — 2026-12-17

[Bilingual PDF](manuscript/DATUM_L04_Preprint_ES_EN_v0.2.1.pdf) · [Source manuscript](manuscript/DATUM_L04_Preprint_ES_EN_v0.2.1.md) · [Rights and release](publication/RIGHTS_AND_RELEASE.md) · [SHA-256 manifest](publication/PUBLICATION_MANIFEST.json).

Author authorized dissemination as an exploratory preprint on 2026-12-17. Not peer-reviewed or field-validated; not an operational recommendation. No DOI assigned to this line. Original text CC BY 4.0; code MIT; third-party data retain their rights.

## Historical editorial candidate v0.2 (2026-12-17)

[Revised bilingual manuscript](manuscript/DATUM_L04_Candidate_ES_EN_v0.2.md) · [Critical review](review/REVIEW_ES_EN.md) · [Audit manifest](review/REVIEW_MANIFEST.json).

Paired synthetic no-fault counterfactual: 15/30 common-drift alarm overlaps also occurred without faults; no new alarm point. Literal four-reading sensitivity in LRO increases unmatched groups to 1,737. No actual probe-fault validation. Earlier pilot and external experiment outputs remain unchanged; this candidate supersedes prior editorial interpretations, not the frozen evidence. Historical candidate, superseded by v0.2.1 above.

## Research question and preliminary findings

Can redundant sensors help distinguish instrument faults from a genuine process change? L04-E01 **synthetic** pilot: 180 independent seven-day series (30 per fault/clean category), two sensors with independent noise and common underlying process. Combined rules detected 30/30 individual drift episodes versus 15/30 for single-sensor rules, with 25.92 h mean delay among detected events versus 7.83 h among the smaller single-sensor detected subset. These delays are not directly comparable because the detected subsets differ. Common drift: 15/30 for both combined and single rules, not attributable to redundancy; other process alarms may overlap fault intervals.

The post-hoc frozen-threshold discrepancy-only ablation detected 30/30 individual drift episodes, mean delay 43.99 h, and 0/30 common drifts. No false groups in these synthetic series for discrepancy alone; this is not a real-world false-positive guarantee. See [summary](pilot/L04_summary.csv), [discrepancy-only analysis](pilot/L04_discrepancy_only_exploratory.csv) and [audit](pilot/audit_existing.json). A mismatch does not identify which sensor is faulty, and shared bias may be invisible.

## External observational comparison L04-E02 (completed)

Three 2017 QC-annotated dissolved oxygen series from Logan River Observatory were acquired and byte-verified (Jones et al., 2022, [CC BY 4.0 dataset](https://doi.org/10.4211/hs.a6ea89ae20354e39b3c9f1228997e27a)). 105,076 observations, 302 annotated points and 35 episodes. Frozen single-sensor rules detected 6/302 points (1.99%) and 4/35 episodes (11.43%); 846 alarm groups did not overlap an annotation (5.41 per eligible sensor-week). Unfavorable result, no post-hoc retuning. No independent fault truth or co-located redundant instruments, thus no validation of redundancy or trout farm diagnostics.

[Bilingual report](lro/REPORT_ES_EN.md) · [E02 protocol](lro/PROTOCOL_L04_E02_ES_EN.md) · [metrics](lro/results/metrics.csv) · [evidence](lro/results/evidence.json) · [independent verification](lro/verification.json).

## Candidate source IVL C343 (pending)

Samuelsson et al. (2018), [10.2166/wst.2018.350](https://doi.org/10.2166/wst.2018.350), describes high-frequency dissolved oxygen sensor fault experiments at water resource recovery facilities. The paper states that preprocessed data are available through IVL report C343 under CC BY 4.0; a thesis describes a different licensing designation. No downloadable dataset bytes or direct file-specific licensing record has been verified here. For IVL C343, acquisition, integrity, schema, units, labels and rights remain pending. A wastewater impulse-response study is not the same as validation in aquaculture. Royer IN/OUT are different measurement locations, not redundant fault-labelled probes, and are not usable as fault ground truth. Do not infer sensor malfunction from spatial differences.

## Reproduction and evidence

The frozen [joint synthetic pilot protocol](pilot/PROTOCOL_ES_EN.md), [sources](pilot/SOURCES_ES_EN.md), [code](pilot/run.py), and [execution manifest](pilot/evidence.json) are preserved. Run all three synthetic pilots together with `python pilot/run.py --output-root <existing-directory>` in an environment with NumPy, pandas and matplotlib. Arrow/DuckDB are used only if available. The original run reported deterministic repeat; hashes of all nine CSV tables and six figures were independently matched on 2026-12-17. This draft contains only the relevant summary/scenario tables; other artifacts can be regenerated; the full original archive remains in DATUM LAB. No employer data are used.

## Scientific status

Exploratory research only. No scientific acceptance, operational threshold, deployment, independent field validation or DOI for this line is claimed. Release authorization applies only to the v0.2.1 exploratory preprint. Third-party sources retain their respective rights. Original software is covered by the repository MIT license.

[L01 — Biometric sampling](https://github.com/p0p1as71/datum-trout-biometric-sampling) · [L01 preprint](https://doi.org/10.5281/zenodo.25167461)
