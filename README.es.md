<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-es-dark.svg">
  <img alt="pesquisas-eleitorais-2026: 23 oct 2026: mediana 51,0%, 77% de probabilidad según el modelo para Flávio. El promedio de encuestas subestimó a la derecha en 6 de 6 primeras vueltas." src="assets/brand/banner-es-light.svg" width="100%">
</picture>

**El promedio de las encuestas finales subestimó a la derecha en la primera vuelta de las seis elecciones de 2002 a 2022; en la segunda vuelta de esos años el error típico fue de 1,25 puntos y el mayor, de 2,5, en 2002. La dirección del error varió entre elecciones. El 23 de octubre de 2026, dos días antes de la segunda vuelta, la mediana de las encuestas daba a Flávio Bolsonaro el 51,0% de los votos válidos, y el modelo, un 77% de probabilidad de ganar. Lula ganó con el 51,79%. De las siete predicciones registradas, una acertó, una acertó en parte y cinco fallaron.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Italiano](README.it.md) · [עברית](README.he.md)

![código: GPL-3.0-or-later](https://img.shields.io/badge/code-GPL--3.0--or--later-0f766e)
![texto y figuras: CC BY 4.0](https://img.shields.io/badge/text-CC--BY--4.0-0f766e)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0f766e)
![pruebas: 10](https://img.shields.io/badge/tests-10_passing-0f766e)
![reproducible: cadena SHA-256](https://img.shields.io/badge/reproducible-SHA--256_chain-0f766e)
![encuestas recogidas el 2026-10-23](https://img.shields.io/badge/polls%20collected-2026--10--23-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18555/badge)](https://www.bestpractices.dev/projects/18555)

</div>

> [!IMPORTANT]
> **Hallazgo.** El 23 de octubre de 2026, dos días antes de la segunda vuelta, la mediana de la encuesta elegible más reciente
> recogida de cada uno de los 17 institutos daba a Flávio Bolsonaro 51,0% de los votos válidos. Aplicando a
> esa mediana el error histórico de los promedios de las encuestas finales en las seis segundas vueltas presidenciales de 2002
> a 2022 (1,25 puntos porcentuales), el modelo le daba 77% de probabilidad de ganar con sus supuestos centrales (de
> 55% a 79% entre los escenarios del modelo central sin ajuste de sesgo): favorito, con mucha incertidumbre. En la
> primera vuelta, el promedio de las encuestas finales subestimó al candidato de derecha en las seis elecciones de 2002 a 2022; en la
> segunda vuelta, el error histórico medio fue de −0,30 puntos porcentuales (error estándar 0,54, 4 de
> 6 elecciones con signo negativo), sin evidencia concluyente de sesgo direccional.

> [!WARNING]
> **Una fotografía fechada, no la lectura de hoy.** La previsión original para la segunda vuelta de 2026 refleja las encuestas disponibles
> el 23 de octubre de 2026. Este repositorio se creó en esa fecha, antes del voto, y la previsión original se conservó sin cambios: el resultado y el veredicto
> de las siete predicciones están en [`PREREGISTRATION.md`](PREREGISTRATION.md). El análisis histórico y la comparación
> entre institutos hasta 2022 no dependen de esa fecha.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-es-dark.svg">
  <img alt="51,0% segunda vuelta: mediana de Flávio en votos válidos, encuesta más reciente de cada uno de los 17 institutos; 77% probabilidad de Flávio según el modelo, escenario central; de 55% a 79% en otros centros, sin ajuste de sesgo; 6/6 primeras vueltas, de 2002 a 2022, en que el promedio de encuestas finales subestimó a la derecha; 1,25 pp error típico (RMS) del promedio de las encuestas en las seis segundas vueltas presidenciales, de 2002 a 2022" src="assets/brand/cards-es-light.svg" width="100%">
</picture>

Artículo, solo en portugués: <https://ulissesflores.com/artigos/pesquisas-eleitorais-2026>. Versión técnica, también en portugués:
[`artigo/artigo-v1.md`](artigo/artigo-v1.md).

Este repositorio guarda los datos y el código de un estudio sobre la precisión de las encuestas presidenciales brasileñas, el lado hacia el que se equivocan y lo que decían las encuestas antes de la segunda vuelta de 2026: las encuestas finales presidenciales de 1989 a 2026, 4.974 observaciones elegibles de encuestas de fin de campaña de presidente, gobernador y alcalde de 2012 a 2022 (primera vuelta hasta 21 días y segunda vuelta hasta 14 días antes del voto), las 38 rondas de la segunda vuelta de 2026 contrastadas con el registro del Tribunal Superior Electoral (TSE), el código que recalcula cada tabla y pruebas que comprueban resultados publicados seleccionados. El texto del estudio está en `artigo/`, en portugués; el código, las columnas de datos y los comentarios mantienen ese idioma.

## Qué aporta este repositorio

1. **Una base larga y abierta, con linajes.** Encuestas finales presidenciales de 1989 a 2026 y 4.974 observaciones elegibles de encuestas de fin de campaña de presidente, gobernador y alcalde de 2012 a 2022 (la base de Pindograma, rehecha con código propio: en 113 institutos emparejados, los recuentos de encuestas reconstruidos suman 72% de los recuentos publicados, y los errores medios tienen correlación 0,90). Ibope e Ipec, DataPoder360 y PoderData, Atlas Político y AtlasIntel entran como linajes.
2. **Una prueba de persistencia.** Si la precisión de cada instituto, relativa a los competidores en la misma contienda, se repite entre períodos. Se repite poco: la correlación de rangos de Spearman del error absoluto relativo del margen está entre 0,06 y 0,38, y el último corte (2022) da 0,06. El error absoluto relativo por candidato persiste más en los cortes anteriores (hasta 0,70) y llega a 0,20 en el último.
3. **Conformidad verificable y previsiones registradas.** Cada ronda de 2026 del agregado se buscó en el dato abierto de registro del TSE y se comparó en cargo, fecha final del trabajo de campo y número de entrevistas; contratante, margen y confianza se extraen junto. De las 40 filas, 34 coinciden con el registro y 6 difieren en el número de entrevistas (5 de esas rondas están en el agregado). Siete predicciones constan en [`PREREGISTRATION.md`](PREREGISTRATION.md), fechadas por el primer commit del repositorio (23 de octubre de 2026); no hay sello de tiempo externo, y ese archivo queda fuera del sello de integridad.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-es-dark.svg">
  <img alt="Error del promedio de las encuestas finales para el candidato de derecha, por elección (puntos porcentuales): Primera vuelta 2002 −1,78; Primera vuelta 2006 −6,74; Primera vuelta 2010 −1,82; Primera vuelta 2014 −7,18; Primera vuelta 2018 −5,71; Primera vuelta 2022 −3,29; Segunda vuelta 2002 −2,50; Segunda vuelta 2006 −0,90; Segunda vuelta 2010 −0,41; Segunda vuelta 2014 1,08; Segunda vuelta 2018 0,97; Segunda vuelta 2022 −0,04" src="assets/brand/chart-es-light.svg" width="100%">
</picture>

## Véalo funcionar

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Grabación de terminal: python3 -I make_provenance.py --verify recalcula el sello y muestra provenance verified con el hash de la cadena; python3 -I run_all.py reproduce los resultados, ejecuta las diez pruebas y comprueba el sello otra vez" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## De un vistazo

| | |
|---|---|
| Datos recogidos | 23 de octubre de 2026 (encuestas y el archivo de registro del TSE de ese día) y 23 de diciembre de 2026 (resultado oficial de la segunda vuelta) |
| Segunda vuelta de 2026 | 38 rondas de 17 institutos en el agregado; 40 rondas en los datos (véase Resultados) |
| Historia | encuestas finales presidenciales de 1989 a 2022; 4.974 encuestas elegibles de fin de campaña de 2012 a 2022 |
| Cálculo | solo la biblioteca estándar de Python (3.11+); Pillow es opcional, para la imagen de portada |
| Sello | una cadena SHA-256 sobre código, pruebas, datos de entrada y resultados (números normalizados a seis decimales) |
| Pruebas | 10 pruebas selladas de resultados publicados seleccionados (`tests/`); las pruebas del README (`tests_readme/`) quedan fuera del sello |
| Licencias | código GPL-3.0-or-later; texto, tablas y figuras CC-BY-4.0 |

## Inicio rápido

```bash
git clone https://github.com/ulissesflores/pesquisas-eleitorais-2026.git
cd pesquisas-eleitorais-2026
python3 -I run_all.py
python3 -m unittest discover -s tests_readme
```

Últimas líneas esperadas del tercer comando, `python3 -I run_all.py` (el hash es el `chain_hash` de `output/provenance.json`):

```text
[ok] test_numeros_publicados.py::test_conformidade_tse
[ok] test_numeros_publicados.py::test_texto_do_site
[ok] test_numeros_publicados.py::test_determinismo
provenance verified: <chain_hash de output/provenance.json>
```

## Resultados

La segunda vuelta, como instantánea del 23 de octubre de 2026 (antes del resultado):

| Pregunta | Respuesta |
|---|---|
| Centro de la segunda vuelta | 51,0% Flávio contra 49,0% Lula: mediana de la encuesta elegible más reciente recogida de cada uno de los 17 institutos (la mediana de las 38 rondas es 51,1%) |
| Probabilidad de victoria de Flávio según el modelo | 77%: el error histórico de los promedios de las encuestas hechas en los siete días anteriores al voto (1,25 puntos) combinado con la incertidumbre de bootstrap de la mediana (1,26 puntos en total), t de Student con 6 grados de libertad, sin ajuste de sesgo; 69% solo con los 8 institutos que tienen 20 o más encuestas finales entre 2012 y 2022; 55% si la caída de principios de octubre hubiera continuado; de 92% a 62% para otras escalas de error (0,7 a 3,3 puntos) |
| ¿Las encuestas finales de la primera vuelta de 2026 subestimaron a Flávio? | De las 12 encuestas finales, 11 permiten una comparación directa, y las 11 lo registraron por debajo de la cuota oficial de votos válidos: 10 por más de medio punto, Veritá por 0,03, dentro del redondeo. Palver publicó porcentajes sobre el total de votos, no sobre los votos válidos. Error medio de su porcentaje entre los dos principales candidatos, en las 12: −1,89 puntos (−2,17 sin Palver); de su porcentaje de votos válidos, en las 11: −3,89 puntos. Las mismas 11 erraron con Lula en ambos sentidos: 4 por debajo y 4 por encima por más de medio punto, 3 con una diferencia de hasta medio punto |
| ¿La segunda vuelta repite el error de la primera? | No según los datos históricos: correlación −0,61 entre los dos errores (n = 6) |
| ¿La precisión pasada predice la futura? | Poco: Spearman de 0,06 a 0,38 en el error relativo del margen |
| ¿Algún instituto se equivoca siempre hacia el mismo lado? | Patrones sugestivos, ninguno concluyente; exploratorio, en 12 institutos seleccionados: respecto de los competidores, Veritá se inclinó hacia el PT en 0 de 5 ciclos electorales y Paraná en 0 de 4 |

El error del promedio de las encuestas finales para el candidato de derecha, en votos válidos y puntos porcentuales (negativo
significa subestimado; encuestas hasta 7 días antes del voto; el gráfico de arriba representa estas filas):

| Elección | Primera vuelta | Segunda vuelta |
|---|---:|---:|
| 2002 | −1,78 | −2,50 |
| 2006 | −6,74 | −0,90 |
| 2010 | −1,82 | −0,41 |
| 2014 | −7,18 | 1,08 |
| 2018 | −5,71 | 0,97 |
| 2022 | −3,29 | −0,04 |

De las 40 rondas de `dados/rodadas_2t.csv`, 38 entran en el agregado. Una ronda de Alfa Inteligencia (registro BR-08496/2026) queda fuera porque el informe le atribuye 2.700 entrevistas y el registro del TSE dice 1.200, y 2.700 es el tamaño de la muestra de otro registro; una ronda de CNT/MDA del 2 de octubre queda fuera porque sus porcentajes no pudieron confirmarse en la fuente. Pequeñas diferencias de muestra entre informe y registro permanecen en 5 rondas del agregado.

## Qué se afirma y qué no

| Afirmado (y probado) | No afirmado |
|---|---|
| Los números de las tablas, recalculables a partir de `dados/` | Que las predicciones acertaron: cinco de las siete fallaron, y las encuestas más recientes de los 17 institutos disponibles hasta el 23 de octubre de 2026 sobreestimaron el porcentaje de votos válidos de Flávio (clasificación de diciembre en [`PREREGISTRATION.md`](PREREGISTRATION.md); resultados numéricos en `resultados/placar.json`, calculados por `codigo/placar.py`) |
| La calibración histórica del error, a partir de seis segundas vueltas presidenciales | Que 77% sea una frecuencia de largo plazo: es una conjetura implicada por el modelo, a partir de seis elecciones, construida sobre el error de promedios de las encuestas hechas en los siete días anteriores al voto y aplicada a una mediana de las encuestas más recientes, y es la lectura del 23 de octubre de 2026, no la de hoy |
| Ningún patrón direccional concluyente entre los 12 institutos evaluados por ciclo electoral | La ausencia de sesgo en cualquier instituto: no rechazar una hipótesis nula no la prueba, y no todos los institutos fueron probados |
| Los porcentajes recogidos el 23 de octubre de 2026 y el archivo del TSE de ese día son evidencia que se conserva sin cambios | Que las encuestas puedan recogerse de nuevo: los informes cambian y el TSE regenera el archivo cada día (véase [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)) |
| Las predicciones se registraron en el repositorio el 23 de octubre de 2026 | Un sello de tiempo externo de esa fecha: no existe, solo las fechas de los commits |

## Integridad

```bash
python3 -I make_provenance.py --verify
```

Una cadena SHA-256 sella el código, las pruebas, los datos de entrada declarados, los resultados (números normalizados a seis decimales) y la versión técnica del artículo. `PREREGISTRATION.md`, `make_provenance.py`, los archivos README, las imágenes de `assets/` y `tests_readme/` quedan fuera del sello (la grabación de la demostración muestra el hash de la cadena, así que no puede estar dentro). Detalles y límites en [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Estructura

```text
codigo/        scripts (orden en run_all.py)
dados/         rondas y series (URL de fuente en las encuestas recogidas); externo/ = copias reducidas del TSE (rehechas con codigo/reduz_tse.py) y Pindograma, sin cambios salvo una columna retirada; ambos difieren de su fuente por privacidad (docs/privacy-removals.md)
resultados/    salidas JSON/CSV
artigo/        versión técnica (artigo-v1.md, montada desde artigo-v1.src.md)
site/          fuente del artículo del sitio y material generado (MDX, conjuntos de datos de los gráficos, portada)
tests/         números publicados como aserciones (sellado)
tests_readme/  arte del README y README en cinco idiomas fijados a los datos (fuera del sello)
assets/        arte del README dibujado por código (brand/) y grabación de terminal (demo/)
docs/          adr/ (decisiones), community/ (guías traducidas), laudos/ (auditoría independiente)
output/        sello de procedencia
```

## Cómo contribuir, seguridad, licencia

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (informe las
vulnerabilidades en privado) · guías traducidas en [`docs/community/`](docs/community/) · código bajo
[GPL-3.0-or-later](LICENSES/GPL-3.0.txt); texto, tablas y figuras bajo [CC BY 4.0](LICENSES/CC-BY-4.0.txt); los datos de terceros
conservan las licencias de origen, véase el [`NOTICE`](NOTICE).

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Sitio web](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Cómo citar

```bibtex
@software{flores_pesquisas_eleitorais_2026,
  author  = {Flores, Carlos Ulisses},
  title   = {Pesquisas eleitorais 2026: acurácia, direção do erro e cenários do 2º turno},
  year    = {2026},
  version = {0.2.0},
  url     = {https://github.com/ulissesflores/pesquisas-eleitorais-2026}
}
```

Esta versión no tiene DOI. Metadatos legibles por máquina: [`CITATION.cff`](CITATION.cff) y [`codemeta.json`](codemeta.json).

## Referencias fundamentales

- Mosteller, F., Hyman, H., McCarthy, P. J., Marks, E. S., & Truman, D. B. (1949). *The pre-election polls of 1948* (Bulletin 60). Social Science Research Council.
- Martin, E. A., Traugott, M. W., & Kennedy, C. (2005). A review and proposal for a new measure of poll accuracy. *Public Opinion Quarterly, 69*(3), 342-369. <https://doi.org/10.1093/poq/nfi044>
- Shirani-Mehr, H., Rothschild, D., Goel, S., & Gelman, A. (2018). Disentangling bias and variance in election polls. *Journal of the American Statistical Association, 113*(522), 607-614. <https://doi.org/10.1080/01621459.2018.1448823>
- Jennings, W., & Wlezien, C. (2018). Election polling errors across time and space. *Nature Human Behaviour, 2*(4), 276-283. <https://doi.org/10.1038/s41562-018-0315-6>
- Pindograma (2024). Ranking de institutos de pesquisa. <https://github.com/pindograma/ranking_de_institutos>

---

**Corrección, 2026-12-23.** La tabla de resultados contaba las 12 encuestas finales de la primera vuelta por debajo del porcentaje oficial de Flávio. Los porcentajes de Palver son sobre el total de votos, no los válidos: solo las otras 11 son comparables. El error medio, −3,57 con las bases mezcladas, ahora es −3,89. La versión técnica sellada, [`artigo/artigo-v1.md`](artigo/artigo-v1.md), mantiene el anterior.
