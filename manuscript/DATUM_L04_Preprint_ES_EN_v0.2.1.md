# L04 — Límites de las reglas y la redundancia de sondas de oxígeno / Limits of oxygen probe rules and redundancy

**Ricardo Rubio Albacete · DATUM LAB** · 2026-12-17 · Preprint exploratorio v0.2.1 — difusión autorizada, sin validación de campo / release-authorized exploratory preprint, no field validation.

**ORCID:** [0009-0000-2425-584X](https://orcid.org/0009-0000-2425-584X) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) (texto original / original manuscript).

## Español

### Resumen y piloto sintético E01

Se evalúan reglas de salto, inmovilidad y falta de dato, con y sin una segunda sonda simultánea. E01 simuló 180 series independientes de siete días (30 por tipo: limpio, deriva individual, pico, bloqueo, faltante y deriva común), con ruido de 0,04 mg/L y descensos reales del proceso. Discrepancia sostenida: diferencia absoluta >0,3 mg/L durante cuatro lecturas. Una revisión contrafactual posterior reconstruye las 120.960 filas con el mismo proceso y ruido, sin fallo. Para deriva común, las 15/30 coincidencias observadas con reglas unisonda y combinadas también aparecen sin fallo; ningún episodio contiene un aviso nuevo. Discrepancia sola: 30/30 derivas individuales y 0/30 comunes. La coincidencia temporal de aviso y fallo no identifica una avería. E02 contrasta únicamente reglas unisonda con anotaciones reales en un río. No hay validación en piscifactoría ni diagnóstico de averías demostrado.

### Objetivo y procedencia
Se comprueba si las reglas unisonda congeladas en L04-E01 reconocen anotaciones de anomalías en datos reales de oxígeno disuelto (OD). No se repite el piloto de redundancia con dos sondas: las estaciones del río no son sondas co-localizadas.

Fuente: Jones, A. S., Jones, T., Horsburgh, J. S. (2022), *Supporting data and tools for "Toward automating post processing of aquatic sensor data"*, HydroShare, [DOI](https://doi.org/10.4211/hs.a6ea89ae20354e39b3c9f1228997e27a), CC BY 4.0. Artículo [10.1016/j.envsoft.2022.105364](https://doi.org/10.1016/j.envsoft.2022.105364). Se adquirieron las copias CSV del repositorio público PyHydroQC, fijadas al commit y huellas registrados en `results/evidence.json`. Sus bytes se comprobaron contra el hash Git del archivo original. Un manifiesto y archivo completo se conservan privadamente en DATUM LAB. No se divulgan aquí observaciones individuales.

### Método
Tres series anuales de 2017 con anotaciones técnicas de OD y correcciones: MainStreet, FranklinBasin y Mendon; muestreo nominal de 15 minutos. Se descartaron cuatro series parciales de 2020 con control de calidad insuficiente y el ejemplo MS2017 sin anotaciones. Selección exploratoria por disponibilidad, no muestra aleatoria. Se conservó la secuencia temporal original sin rellenar 44 huecos de muestreo. 11 valores corregidos inválidos (negativos) quedaron registrados sin interpretarlos como OD; todos tenían una anotación. Los 105.076 registros fueron elegibles conforme al protocolo. Las anotaciones no vacías se interpretan según la definición de los autores; los registros sin anotación y con corrección válida son negativos de referencia, no prueba de ausencia de fallo.

Reglas causales sin ajuste al conjunto: salto >0,6 mg/L entre lecturas contiguas; cuatro cambios consecutivos exactamente nulos (cinco valores idénticos); lectura ausente/inválida. Se evalúan por separado y combinadas. Los huecos interrumpen la continuidad, no son imputados ni se les inventan etiquetas.

### Resultados

| Estación | Registros | Etiquetados | Episodios anotados | Detectados, combinadas | Grupos sin coincidencia |
|---|---:|---:|---:|---:|---:|
| MainStreet | 35.019 | 221 | 12 | 1 | 369 |
| FranklinBasin | 35.032 | 51 | 11 | 2 | 265 |
| Mendon | 35.025 | 30 | 12 | 1 | 212 |
| **Total** | **105.076** | **302** | **35** | **4** | **846** |

| Método | TP | FP | FN | Episodios detectados / 35 | Grupos sin coincidencia |
|---|---:|---:|---:|---:|---:|
| Salto | 1 | 0 | 301 | 1 | 0 |
| Valor inmóvil | 5 | 1.801 | 297 | 3 | 845 |
| Ausencia/inválido | 0 | 1 | 302 | 0 | 1 |
| **Combinadas** | **6** | **1.802** | **296** | **4** | **846** |

Combinadas: sensibilidad de puntos 1,99%, precisión 0,332%, F1 0,00569; detección de episodios 11,43%, demora media entre los cuatro episodios detectados 1,0625 h. Exposición conjunta de 156,363 semanas-sensor; 5,41 grupos de alarma sin coincidencia por semana-sensor. Los grupos sin coincidencia se definen en relación con las anotaciones, no como falsos positivos confirmados por una inspección independiente.

El archivo de calibración de MainStreet recoge 13 ajustes documentados (2014–2017), entre −0,40 y +0,26 mg/L; magnitud absoluta media 0,215 mg/L. Tres intervalos de 2017 registran ajustes de −0,25, −0,16 y +0,125 mg/L respectivamente. Se documentan coincidencias temporales, no sensibilidad de detección de deriva. Ni el tamaño de ajuste ni las anotaciones permiten atribuir causalidad a biofilm.

### Sensibilidad a la regla de inmovilidad

El protocolo E01 decía cuatro lecturas iguales, pero el código exige generalmente cinco (cuatro cambios nulos). E02 implementó cinco de forma explícita. Con cuatro lecturas en LRO se detectan 8/35 episodios anotados y aparecen 1.737 grupos sin coincidencia, frente a 4/35 y 846 con cinco. No se cambia ni se optimiza la regla original.

### Interpretación y límites
La regla de inmovilidad produce muchas alarmas en lecturas reales de resolución finita. La combinación unisonda, sin reajuste posterior, concuerda poco con la referencia técnica. No se demuestra diagnóstico de averías, deriva o ensuciamiento. El resultado **desfavorable** limita la generalización del piloto sintético E01 y motiva un nuevo protocolo separado con observaciones redundantes, calibraciones y anotaciones independientes. No cambiar retrospectivamente E01/E02 ni generalizar a trucha. No seleccionar un umbral de operación.

### Reproducción
Los tres CSV agregados se regeneraron dos veces y sus SHA-256 coinciden exactamente. Una implementación independiente en Python estándar verificó 16 filas de métricas, incluidas tasas y demoras; cuatro entradas y tres salidas cotejadas. La primera versión de ese verificador tenía un error de selección de método que fue corregido; el cálculo principal y sus archivos no cambiaron. Las dependencias y huellas constan en `results/evidence.json`. No se realizó verificación Parquet/Arrow o DuckDB en este ejercicio; pendiente si se incorpora a la aceptación.

Desde este directorio, obtener las cuatro fuentes originales usando las URL fijadas del manifiesto y guardarlas sin cambios en un directorio existente `originals`. Ejecutar con Python, NumPy y pandas:

```bash
python lro_audit.py --source-dir originals --output-root .
python verify_lro.py originals results
```

El script verificará los hashes Git y creará un nuevo directorio de resultados sin sobrescribir entradas. El verificador compara el resultado conservado contra los originales. Para una nueva ejecución, especificar el directorio nuevo en lugar de `results`.

## English

### Abstract and synthetic pilot E01

E01 generated 180 independent seven-day time series (30 per fault type: clean, individual drift, spike, stuck, missing and common drift), with independent probe noise of 0.04 mg/L, actual process drops, simple single-probe rules and sustained inter-probe discrepancy >0.3 mg/L for four readings. Post-hoc counterfactual regeneration of 120,960 rows keeps the same process/noise without fault. All 15/30 single and combined alarm coincidences during common drift also occur without the fault, with no new alert point within the interval. Discrepancy-only 30/30 individual drift and 0/30 common drift. Temporal coincidence is not fault attribution. E02 addresses only single-probe rules versus river technician annotations, not actual failure diagnosis or trout validation.

### Objective and provenance
This exploratory benchmark checks whether the frozen L04-E01 single-sensor rules match technician anomaly annotations in observed dissolved oxygen (DO) series. It cannot evaluate redundant instruments: river stations are different locations. Source: Jones, Jones and Horsburgh (2022), HydroShare DOI [10.4211/hs.a6ea89ae20354e39b3c9f1228997e27a](https://doi.org/10.4211/hs.a6ea89ae20354e39b3c9f1228997e27a), CC BY 4.0; related article [10.1016/j.envsoft.2022.105364](https://doi.org/10.1016/j.envsoft.2022.105364). Exact source files retrieved from PyHydroQC at the pinned commit and Git blob hashes in the evidence manifest. Full original evidence is retained privately; individual observations are not redistributed here.

### Methods
Three QC-available annual 2017 series (MainStreet, FranklinBasin, Mendon), nominal 15 min intervals. Four partial 2020 files lacked sufficient DO QC, and MS2017 example lacked correction/qualifier columns. The subset is availability-based, not random. All source timestamps are preserved; 44 missing grid slots were not imputed. Eleven invalid corrected values retained with their explicit qualifiers; none interpreted as DO. All 105,076 observed rows met the protocol's reference eligibility. Non-null qualifiers are anomaly labels, following source code; no qualifier with valid corrected value is a reference negative, not proven absence of a fault.

Causal raw-only rules, with no tuning: adjacent change >0.6 mg/L; four consecutive identical changes (five identical readings); missing/invalid observations; OR combination. Reset at temporal gaps. See bilingual protocol for episode/group definitions.

### Results
The three series contain 302 technician-qualified points in 35 contiguous episodes. Combined rules detected 6/302 points (1.99% recall), with 1,802 additional alarm points (0.332% precision, F1 0.00569). They detected 4/35 episodes (11.43%); 846 alarm groups did not overlap an annotated episode (5.41 per eligible sensor-week; total exposure 156.363 weeks). Mean delay among the four detected annotated episodes: 1.0625 h. The jump rule detected one episode, flat rule three, and missing/invalid rule none. See the complete site/method tables above and `results/metrics.csv`.

The documented MainStreet calibration file contains 13 adjustments from 2014–2017, signed range −0.40 to +0.26 mg/L, mean absolute adjustment 0.215 mg/L. Three intervals in 2017 list adjustments −0.25, −0.16 and +0.125 mg/L. Their alarm overlap is descriptive, not drift detection sensitivity.

### Post-hoc flat rule sensitivity
E01 protocol wording says four equal readings but the implementation usually requires five (four zero changes). E02 explicitly implements five. Literal four-reading sensitivity in LRO yields 8/35 episodes and 1,737 unmatched groups versus 4/35 and 846 with five. No original threshold change or optimization.

### Interpretation and limitations
The repeated-value rule produces frequent alarms on finite-resolution real values. Frozen single-sensor rules have low agreement with this technician reference. The unfavorable result restricts generalization of the synthetic E01 pilot. Neither annotation nor correction is independent evidence of mechanical sensor failure, and multiple fault types cannot be inferred. No spatial redundancy, aquaculture validation, biological or operational threshold recommendation; no post-hoc retuning. A separate confirmatory protocol needs co-located measurements plus calibration and fault-reference evidence.

### Reproduction
Exact SHA-256 output equality across two runs; independent standard-library audit verifies all 16 metric rows, rates and delays, four inputs and three outputs. An initial independent verifier method-selection bug was corrected; the primary computation and output files remained unchanged. Package versions and hashes are included in the original evidence. Arrow/DuckDB checks not executed for this experiment. Use the same commands and pinned source URLs described above; never overwrite source files. This is an exploratory report, not release authorization or scientific acceptance.


## Declaración editorial / Editorial statement

Trabajo exploratorio de DATUM LAB, con asistencia de IA en diseño, código, ejecución, revisión y redacción. El autor autorizó su difusión como preprint exploratorio el 17 de diciembre de 2026. No ha pasado revisión por pares ni aceptación científica de campo. No contiene datos empresariales privados; las observaciones originales de terceros no se incluyen en el documento. Texto original: CC BY 4.0; código: MIT. Los datos de terceros conservan sus propios derechos y no se redistribuyen. / AI assisted design, code, execution, review and drafting. The author authorized distribution as an exploratory preprint on 17 December 2026. Not peer-reviewed or scientifically accepted for field use. No private employer data; third-party observations are not included. Original manuscript: CC BY 4.0; code: MIT. Third-party data retain their own rights and are not redistributed.

---

## Anexo histórico / Historical appendix

El dictamen de revisión v0.2 se conserva sin alterar como evidencia del estado previo a la autorización de difusión. Las referencias a aprobación o licencia pendientes en ese dictamen son históricas, no el estado editorial de v0.2.1. No se modifican cálculos ni limitaciones. / The v0.2 review is preserved unchanged as evidence of pre-release status. Its pending authorization and licensing statements are historical, not the editorial status of v0.2.1. Calculations and scientific limitations are unchanged.

## L04 — Revisión crítica v0.2 / Critical review v0.2

17 de diciembre de 2026 · DATUM LAB · Revisión asistida por IA, no revisión por pares ni aprobación del autor. / AI-assisted review, neither peer review nor author approval.

## Español
- **Corrección interpretativa esencial:** se regeneraron las 120.960 filas sintéticas (180 × 672), error numérico máximo 5,00e−12 mg/L frente a CSV y coincidencia de todas las etiquetas/avisos. Se reprodujo cada secuencia con los mismos valores reales/ruido pero sin inyección de fallo (contrafactual sintético). La regla unisonda y la combinada producen 15/30 coincidencias durante deriva común incluso sin fallo, y ningún punto de aviso nuevo atribuible a la deriva. No interpretar 15/30 como detección de deriva. Para deriva individual, unisonda 15/30 coincidentes también presentes sin fallo, cero episodios con aviso nuevo; discrepancia sola 30/30, cero coincidencias sin fallo. Combinada 30/30 con puntos nuevos en 30/30, pero 15/30 ya habrían tenido una alarma por proceso. El contrafactual separa una parte de la confusión, no atribuye causalidad a datos reales.
- **Protocolo vs implementación:** E01 dice cuatro lecturas iguales, pero `sustained(delta==0,4)` exige cuatro transiciones nulas (habitualmente cinco lecturas idénticas; en la primera lectura E01 antepone el propio valor). E01 también habla de inicios fuera de intervalo; su código cuenta grupos que nunca solapan una etiqueta, una definición más permisiva. Se documenta lo ejecutado, no se reescribe el protocolo congelado. E02 excluye la primera transición ficticia y reinicia al faltar una lectura o intervalo.
- **Sensibilidad post hoc a la redacción literal:** E02 LRO, 5 lecturas idénticas (original) 4/35 episodios anotados, 846 grupos sin anotación, 6 TP y 1.802 FP de referencia. Con 4 lecturas idénticas, 8/35, 1.737 grupos sin anotación, 13 TP y 3.538 FP. No ajustar al conjunto ni elegir el umbral por estas cifras. Las anotaciones no son averías verificadas. Un error inicial del nuevo verificador interpretó la cadena NULL como etiqueta; la comparación con las métricas originales falló, se corrigió el parser y los originales no cambiaron.
- **Dictamen:** apto como candidato exploratorio sobre limitaciones de reglas y redundancia. No prueba identificación de sonda culpable ni detección real de deriva/ensuciamiento. Necesita sondas co-localizadas, calibración independiente y registros de fallos verificados, con distintos procesos y resolución. No se redistribuyen observaciones originales; no se han adquirido C343 ni datos de granja. No Arrow/DuckDB en este entorno; comprobación SQLite de agregados sintéticos no equivale a Parquet. Pendientes: revisión de autoría/derechos/autorización de difusión, validación de campo. No activar alarmas ni modificar equipos.

## English
Synthetic reproduction: all 120,960 rows (180 × 672) reconstructed to max difference 5.00e−12 mg/L, all labels/alerts matched. Paired no-fault counterfactual keeps the same process and noise. Common drift: 15/30 coinciding alarms from single and combined detectors also occur without drift; no new alert point within the fault interval. Therefore 15/30 does not demonstrate common-drift detection. Individual drift: single 15/30 also present with no fault; 0 episodes with new alerts. Discrepancy-only 30/30, none in baseline; combined 30/30 with new points, but 15/30 already had process alarms in baseline. This is a synthetic counterfactual, not real fault attribution. E01 wording says four equal readings, implementation four zero transitions (usually five equal readings; initial self-comparison in E01). E01 text says alarm starts outside fault interval; implementation instead counts groups never overlapping a fault. Frozen protocol and original outputs unchanged; report implemented definitions. E02 uses no artificial initial transition and resets at gaps. LRO post-hoc sensitivity: five readings original 4/35 annotated episodes, 846 unmatched groups (6 TP, 1,802 reference FP); four readings 8/35, 1,737 unmatched groups (13 TP, 3,538 reference FP). An initial audit misread literal NULL as a label; original metric comparison failed, parser was corrected; original results unchanged. Technician annotation is not verified sensor failure. No threshold selection, paired field or trout validation; no operational use. Candidate exploratory preprint about limitations only. Author/rights review and release authorization pending.

## Reproducción / Reproduction
Run `python pilot/run.py --output-root .` from repository root. Download exact LRO originals per `lro/results/evidence.json` into an existing directory. Run `python review/check_l04.py <new-pilot-run>/L04_series.csv <originals>` (NumPy and Python standard library). Compare `review/check_l04.json`; provenance in `review/REVIEW_MANIFEST.json` and original manifests. SQLite aggregates are supplementary, not DuckDB/Arrow equivalence.
