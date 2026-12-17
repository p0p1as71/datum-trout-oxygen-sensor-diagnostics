# L04-E02 — Contraste observacional externo / External observational comparison

**Date / Fecha:** 2026-12-17. **Status:** exploratory, not confirmatory. This protocol was written after examining source schema, dates, counts and label availability, but before comparing detector performance. L04-E01 is unchanged.

## Question / Pregunta
Do the three single-sensor rules frozen in L04-E01 agree with technician qualifiers on real dissolved oxygen time series? / ¿Concuerdan las tres reglas de una sola sonda de L04-E01 con las anotaciones técnicas en series reales de OD?

## Source and selection / Fuente y selección

- Jones, A. S., Jones, T., Horsburgh, J. S. (2022), *Supporting data and tools for "Toward automating post processing of aquatic sensor data"*, HydroShare, DOI 10.4211/hs.a6ea89ae20354e39b3c9f1228997e27a, CC BY 4.0. Related article DOI 10.1016/j.envsoft.2022.105364.
- Retrieved byte-exact GitHub CSVs from public AmberSJones/PyHydroQC, commit 1260f16ae254abadcd43d71ee1705c3eea1ea2d4: MainStreet2017.csv, FranklinBasin2017.csv, Mendon2017.csv; plus MainStreet_do_calib_dates.csv. Source code get_data defines a non-null *_qual as labeled anomaly. HydroShare documents units mg/L and timestamps in Mountain Standard Time.
- The initial 2020 files were excluded because most DO records lacked corrected values and qualifiers; MS2017.csv lacks qualifier/correction columns. The three 2017 annual files were selected for QC availability and file accessibility, not randomly, not following inspection of detector performance.
- Keep original files immutable; record SHA-256 and Git blob SHA-1, source commit, sizes and dates. Do not redistribute raw files or row-level derived data in DATUM repositories.

## Evaluation / Evaluación

Use raw DO only in detectors. A non-null do_qual is a technician anomaly label, per source get_data function. Without a qualifier, a finite nonnegative corrected value is a comparison negative (absence of annotation, not independent proof of healthy operation); rows without either are unassessable. Negative/nonfinite raw OD is invalid; missing/invalid alert for these observed rows. Negative corrected values are invalid, not concentrations. Preserve labels even where corrected OD is invalid. No imputed missing timestamp or guessed qualifier semantics.

Freeze rules from E01: absolute adjacent change >0.6 mg/L / 15 min; four consecutive zero changes (five identical consecutive valid observations); missing/invalid raw; combined OR. Reset adjacency at temporal gaps and whenever raw is missing. No thresholds tuned and no model training. No dual-sensor test is possible because stations are not colocated redundant instruments. Output per station and pooled point TP/FP/FN/TN; precision, recall and F1 (undefined if denominator zero). Episodes are maximal contiguous annotated runs (15-min adjacency), no widening; measure fraction with overlapping alarm, alarm groups without overlapping annotation, eligible exposure weeks, false groups per eligible week, first alert delay for detected annotated episodes. Separate annotation group metric from point metrics. Sum denominators when pooling; no confidence intervals treating serial observations as independent.

Separately summarize documented MainStreet calibration adjustments (2014–2017, 13 intervals), and overlap of fixed-rule alarms with the three 2017 declared drift intervals. These intervals are NOT independently verified sensor-failure labels and we do NOT calculate drift recall or interpret any alarm within an interval as a successful drift detection. Report adjustment magnitude and coverage as descriptive evidence only.

## Limits / Límites
Technician annotations/corrected values are imperfect references; gradual drift can be corrected without an explicit qualifier, and observed environmental events can be annotated. No fault cause is inferred from numeric qualifier IDs. River sites are not trout raceways. No validation of the redundant detector, diagnostic specificity, biofouling or farm operational alarm thresholds. Exploratory subset, one year, three sites. No causal inference or claim of scientific acceptance. Record negative results in full.
