# L04-E02 — Observational benchmark / Contraste observacional

**Ricardo Rubio Albacete · DATUM LAB** · 2026-12-17 · Draft / borrador, exploratory.

## Español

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

### Objective and provenance
This exploratory benchmark checks whether the frozen L04-E01 single-sensor rules match technician anomaly annotations in observed dissolved oxygen (DO) series. It cannot evaluate redundant instruments: river stations are different locations. Source: Jones, Jones and Horsburgh (2022), HydroShare DOI [10.4211/hs.a6ea89ae20354e39b3c9f1228997e27a](https://doi.org/10.4211/hs.a6ea89ae20354e39b3c9f1228997e27a), CC BY 4.0; related article [10.1016/j.envsoft.2022.105364](https://doi.org/10.1016/j.envsoft.2022.105364). Exact source files retrieved from PyHydroQC at the pinned commit and Git blob hashes in the evidence manifest. Full original evidence is retained privately; individual observations are not redistributed here.

### Methods
Three QC-available annual 2017 series (MainStreet, FranklinBasin, Mendon), nominal 15 min intervals. Four partial 2020 files lacked sufficient DO QC, and MS2017 example lacked correction/qualifier columns. The subset is availability-based, not random. All source timestamps are preserved; 44 missing grid slots were not imputed. Eleven invalid corrected values retained with their explicit qualifiers; none interpreted as DO. All 105,076 observed rows met the protocol's reference eligibility. Non-null qualifiers are anomaly labels, following source code; no qualifier with valid corrected value is a reference negative, not proven absence of a fault.

Causal raw-only rules, with no tuning: adjacent change >0.6 mg/L; four consecutive identical changes (five identical readings); missing/invalid observations; OR combination. Reset at temporal gaps. See bilingual protocol for episode/group definitions.

### Results
The three series contain 302 technician-qualified points in 35 contiguous episodes. Combined rules detected 6/302 points (1.99% recall), with 1,802 additional alarm points (0.332% precision, F1 0.00569). They detected 4/35 episodes (11.43%); 846 alarm groups did not overlap an annotated episode (5.41 per eligible sensor-week; total exposure 156.363 weeks). Mean delay among the four detected annotated episodes: 1.0625 h. The jump rule detected one episode, flat rule three, and missing/invalid rule none. See the complete site/method tables above and `results/metrics.csv`.

The documented MainStreet calibration file contains 13 adjustments from 2014–2017, signed range −0.40 to +0.26 mg/L, mean absolute adjustment 0.215 mg/L. Three intervals in 2017 list adjustments −0.25, −0.16 and +0.125 mg/L. Their alarm overlap is descriptive, not drift detection sensitivity.

### Interpretation and limitations
The repeated-value rule produces frequent alarms on finite-resolution real values. Frozen single-sensor rules have low agreement with this technician reference. The unfavorable result restricts generalization of the synthetic E01 pilot. Neither annotation nor correction is independent evidence of mechanical sensor failure, and multiple fault types cannot be inferred. No spatial redundancy, aquaculture validation, biological or operational threshold recommendation; no post-hoc retuning. A separate confirmatory protocol needs co-located measurements plus calibration and fault-reference evidence.

### Reproduction
Exact SHA-256 output equality across two runs; independent standard-library audit verifies all 16 metric rows, rates and delays, four inputs and three outputs. An initial independent verifier method-selection bug was corrected; the primary computation and output files remained unchanged. Package versions and hashes are included in the original evidence. Arrow/DuckDB checks not executed for this experiment. Use the same commands and pinned source URLs described above; never overwrite source files. This is an exploratory report, not release authorization or scientific acceptance.
