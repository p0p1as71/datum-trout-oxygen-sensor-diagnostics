# DATUM LAB — Dissolved oxygen sensor diagnostics in freshwater aquaculture (L04)

[Castellano](README.es.md)

**Author:** Ricardo Rubio Albacete · DATUM LAB · [ORCID](https://orcid.org/0009-0000-2425-584X)

## Research question and preliminary findings

Can redundant sensors help distinguish instrument faults from a genuine process change? L04-E01 **synthetic** pilot: 180 independent seven-day series (30 per fault/clean category), two sensors with independent noise and common underlying process. Combined rules detected 30/30 individual drift episodes versus 15/30 for single-sensor rules, with 25.92 h mean delay among detected events versus 7.83 h among the smaller single-sensor detected subset. These delays are not directly comparable because the detected subsets differ. Common drift: 15/30 for both combined and single rules, not attributable to redundancy; other process alarms may overlap fault intervals.

The post-hoc frozen-threshold discrepancy-only ablation detected 30/30 individual drift episodes, mean delay 43.99 h, and 0/30 common drifts. No false groups in these synthetic series for discrepancy alone; this is not a real-world false-positive guarantee. See [summary](pilot/L04_summary.csv), [discrepancy-only analysis](pilot/L04_discrepancy_only_exploratory.csv) and [audit](pilot/audit_existing.json). A mismatch does not identify which sensor is faulty, and shared bias may be invisible.

## Real dataset gate

Samuelsson et al. (2018), [10.2166/wst.2018.350](https://doi.org/10.2166/wst.2018.350), describes high-frequency dissolved oxygen sensor fault experiments at water resource recovery facilities. The paper states that preprocessed data are available through IVL report C343 under CC BY 4.0; a thesis describes a different licensing designation. No downloadable dataset bytes or direct file-specific licensing record has been verified here. Real-data acquisition, integrity, schema, units, labels and rights remain pending. A wastewater impulse-response study is not the same as validation in aquaculture. Royer IN/OUT are different measurement locations, not redundant fault-labelled probes, and are not usable as fault ground truth. Do not infer sensor malfunction from spatial differences.

## Reproduction and evidence

The frozen [joint synthetic pilot protocol](pilot/PROTOCOL_ES_EN.md), [sources](pilot/SOURCES_ES_EN.md), [code](pilot/run.py), and [execution manifest](pilot/evidence.json) are preserved. Run all three synthetic pilots together with `python pilot/run.py --output-root <existing-directory>` in an environment with NumPy, pandas and matplotlib. Arrow/DuckDB are used only if available. The original run reported deterministic repeat; hashes of all nine CSV tables and six figures were independently matched on 2026-12-17. This draft contains only the relevant summary/scenario tables; other artifacts can be regenerated; the full original archive remains in DATUM LAB. No employer data are used.

## Scientific status

Exploratory research only. No scientific acceptance, operational threshold, deployment, independent field validation or DOI for this line is claimed. Repository preparation does not imply authorization to publish. Third-party sources retain their respective rights. Original software is covered by the repository MIT license.

[L01 — Biometric sampling](https://github.com/p0p1as71/datum-trout-biometric-sampling) · [L01 preprint](https://doi.org/10.5281/zenodo.25167461)
