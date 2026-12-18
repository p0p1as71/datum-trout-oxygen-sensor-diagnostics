# DATUM LAB — Diagnóstico de sondas de oxígeno disuelto en acuicultura continental (L04)

## Preprint ilustrado v0.2.3 · 2026-12-18

[English PDF](manuscript/DATUM_L04_Article_EN_v0.2.3.pdf) · [PDF español](manuscript/DATUM_L04_Article_ES_v0.2.3.pdf) · [Suplemento / Supplement](manuscript/DATUM_L04_Supplement_ES_EN_v0.2.3.pdf)

Ediciones separadas por idioma. Investigación exploratoria sin validación de campo ni revisión por pares. Versiones anteriores a continuación.

[English](README.md)

**Autor:** Ricardo Rubio Albacete · DATUM LAB · [ORCID](https://orcid.org/0009-0000-2425-584X)

## Preprint exploratorio v0.2.1 — 17-12-2026

[PDF bilingüe](manuscript/DATUM_L04_Preprint_ES_EN_v0.2.1.pdf) · [Texto fuente](manuscript/DATUM_L04_Preprint_ES_EN_v0.2.1.md) · [Derechos y difusión](publication/RIGHTS_AND_RELEASE.md) · [Manifiesto SHA-256](publication/PUBLICATION_MANIFEST.json).

El autor autorizó su difusión como preprint exploratorio el 17-12-2026. No revisado por pares ni validado en campo; no es una consigna operacional. No hay DOI asignado a esta línea. El texto original está bajo CC BY 4.0, el software MIT; los datos de terceros conservan sus derechos.

## Candidato editorial histórico v0.2 (17-12-2026)

[Manuscrito bilingüe revisado](manuscript/DATUM_L04_Candidate_ES_EN_v0.2.md) · [Revisión crítica](review/REVIEW_ES_EN.md) · [Manifiesto de auditoría](review/REVIEW_MANIFEST.json).

Contrafactual sintético sin fallo: las 15/30 coincidencias de alarma en deriva común también existen sin fallo; ningún nuevo punto de alarma. Con cuatro lecturas iguales, 1.737 grupos sin coincidencia en LRO. Sin validación de averías reales. Los resultados previos quedan intactos; el candidato actual sustituye interpretaciones editoriales anteriores, no las evidencias congeladas. Candidato histórico, sustituido por v0.2.1 arriba.

## Pregunta y hallazgos preliminares

¿Pueden las sondas redundantes ayudar a distinguir fallo instrumental de cambio real del proceso? Piloto **sintético** L04-E01: 180 series independientes de siete días (30 por categoría de fallo o limpia), dos sondas con ruido independiente y proceso subyacente común. Las reglas combinadas detectaron 30/30 derivas individuales frente a 15/30 con las reglas de una sola sonda; demora media de 25,92 h entre los episodios detectados frente a 7,83 h en el subconjunto menor detectado por sonda única. Las demoras no son directamente comparables porque difieren los subconjuntos detectados. Deriva común: 15/30 para ambos enfoques, no atribuibles a la redundancia; otras alarmas de proceso pueden coincidir con intervalos de fallo.

La exploración post-hoc de discrepancia sola con umbral congelado detectó 30/30 derivas individuales, demora media de 43,99 h y 0/30 derivas comunes. Cero grupos falsos en esas series sintéticas para discrepancia sola; no garantiza ausencia de falsos positivos reales. Véanse [resumen](pilot/L04_summary.csv), [análisis de discrepancia sola](pilot/L04_discrepancy_only_exploratory.csv) y [auditoría](pilot/audit_existing.json). Una discrepancia no identifica la sonda culpable y el sesgo compartido puede ser invisible.

## Contraste observacional externo L04-E02 (completado)

Se recuperaron y verificaron tres series de OD de 2017 con anotaciones técnicas de Logan River Observatory (Jones et al., 2022, [datos CC BY 4.0](https://doi.org/10.4211/hs.a6ea89ae20354e39b3c9f1228997e27a)). Total 105.076 observaciones, 302 puntos anotados y 35 episodios. Las reglas unisonda congeladas detectaron 6/302 puntos (1,99%) y 4/35 episodios (11,43%); 846 grupos de alarma sin coincidencia con anotaciones (5,41 por semana-sensor). Resultado desfavorable, sin reajuste posterior. No hay verdad independiente de avería ni sondas redundantes co-localizadas, por lo que E02 no valida la redundancia ni el diagnóstico en trucha.

[Informe bilingüe](lro/REPORT_ES_EN.md) · [protocolo E02](lro/PROTOCOL_L04_E02_ES_EN.md) · [métricas](lro/results/metrics.csv) · [evidencia](lro/results/evidence.json) · [verificación independiente](lro/verification.json).

## Fuente candidata IVL C343 (pendiente)

Samuelsson et al. (2018), [10.2166/wst.2018.350](https://doi.org/10.2166/wst.2018.350), describe experimentos de fallo de sondas de oxígeno de alta frecuencia en depuradoras. El artículo indica que los datos preprocesados están disponibles a través del informe IVL C343 bajo CC BY 4.0; una tesis describe otra denominación de licencia. Aquí no se han verificado el archivo descargable ni su registro específico de licencia. Para IVL C343 siguen pendientes la adquisición, integridad, estructura, unidades, etiquetas y derechos. Un ensayo de respuesta a impulsos en depuradoras no equivale a validación acuícola. IN/OUT de Royer son lugares de medición diferentes, no sondas redundantes etiquetadas; no se pueden usar como verdad de fallo. No inferir averías de diferencias espaciales.

## Reproducción y evidencias

Se preservan el [protocolo congelado del piloto sintético conjunto](pilot/PROTOCOL_ES_EN.md), las [fuentes](pilot/SOURCES_ES_EN.md), el [código](pilot/run.py) y el [manifiesto de ejecución](pilot/evidence.json). Ejecutar los tres pilotos conjuntamente con `python pilot/run.py --output-root <directorio-existente>` en un entorno con NumPy, pandas y matplotlib. Arrow/DuckDB solo se usan si están disponibles. La ejecución original registró repetición determinista; el 2026-12-17 se cotejaron las huellas de las nueve tablas CSV y seis figuras. Este borrador contiene las tablas de resumen/escenarios pertinentes; el resto se puede regenerar y el archivo original completo permanece en DATUM LAB. No se utilizan datos empresariales.

## Estado científico

Investigación exclusivamente exploratoria. No se declara aceptación científica, consigna operativa, despliegue, validación de campo independiente ni DOI para esta línea. La autorización de publicación se limita al preprint v0.2.1. Las fuentes de terceros conservan sus derechos respectivos. El software original se rige por la licencia MIT del repositorio.

[L01 — Biometric sampling](https://github.com/p0p1as71/datum-trout-biometric-sampling) · [L01 preprint](https://doi.org/10.5281/zenodo.25167461)
