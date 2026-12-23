<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-en-dark.svg">
  <img alt="pesquisas-eleitorais-2026: Snapshot of 23 Oct 2026: 51.0% median, 77% model chance for Flávio in the runoff. The poll average underestimated the right in 6 of 6 first rounds." src="assets/brand/banner-en-light.svg" width="100%">
</picture>

**The average of the final polls underestimated the right in the first round of all six elections from 2002 to 2022; in the runoffs of those years the typical error was 1.25 points, the largest was 2.5, in 2002, and the direction varied. On 23 October 2026, two days before the runoff, the median poll put Flávio Bolsonaro at 51.0% of the valid votes, and the model gave him a 77% chance of winning. Lula won with 51.79%. Of the seven registered predictions, one was correct, one was partially correct and five were wrong.**

**English** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

![code: GPL-3.0-or-later](https://img.shields.io/badge/code-GPL--3.0--or--later-0f766e)
![text and figures: CC BY 4.0](https://img.shields.io/badge/text-CC--BY--4.0-0f766e)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0f766e)
![tests: 10](https://img.shields.io/badge/tests-10_passing-0f766e)
![reproducible: SHA-256 chain](https://img.shields.io/badge/reproducible-SHA--256_chain-0f766e)
![polls collected 2026-10-23](https://img.shields.io/badge/polls%20collected-2026--10--23-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18555/badge)](https://www.bestpractices.dev/projects/18555)

</div>

> [!IMPORTANT]
> **Finding.** On 23 October 2026, two days before the runoff, the median of the latest eligible poll collected for each of
> 17 pollsters gave Flávio Bolsonaro 51.0% of the valid votes. Applying to that median the historical error
> of the final poll averages in the six presidential runoffs from 2002 to 2022 (1.25 percentage points), the model gave him
> a 77% chance of winning under its central assumptions (55% to 79% across the central-model scenarios without
> bias adjustment): the favorite, with substantial uncertainty. In the first round, the average of the final polls
> underestimated the right-wing candidate in all six elections from 2002 to 2022; in the runoff, the mean historical error was −0.30 percentage points
> (standard error 0.54, 4 of 6 elections negative), with no conclusive evidence of a directional bias.

> [!WARNING]
> **A dated photograph, not today's reading.** The original forecast for the 2026 runoff reflects the polls available on 23 October
> 2026. This repository was created on that date, before the vote, and the original forecast was kept unchanged: the result and the assessment of the
> seven predictions are documented in [`PREREGISTRATION.md`](PREREGISTRATION.md). The historical analysis and the comparison
> of pollsters through 2022 do not depend on that date.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-en-dark.svg">
  <img alt="51.0% runoff: median of Flávio among valid votes, latest poll of each of 17 pollsters; 77% model chance for Flávio in the central scenario; 55% to 79% across other centers, no bias adjustment; 6/6 first rounds, 2002 to 2022, in which the average of the final polls underestimated the right; 1.25 pp typical error (RMS) of the poll average in the six presidential runoffs, 2002 to 2022" src="assets/brand/cards-en-light.svg" width="100%">
</picture>

Article, in Portuguese only: <https://ulissesflores.com/artigos/pesquisas-eleitorais-2026>. Technical version, also in Portuguese:
[`artigo/artigo-v1.md`](artigo/artigo-v1.md).

This repository holds the data and the code behind a study of how accurate Brazilian presidential polls are, which way they err, and what the polls said before the 2026 runoff: the final presidential polls from 1989 to 2026, 4,974 eligible late-campaign poll observations for president, governor and mayor from 2012 to 2022 (first-round polls up to 21 days and runoff polls up to 14 days before the vote), the 38 runoff rounds of 2026 checked against the electoral court (TSE) registry, the code that recomputes every table, and tests that lock selected published results. The text of the study is in `artigo/`, in Portuguese; the code, data columns and comments keep that language.

## What this contributes

1. **A long, open base, with lineages.** Final presidential polls from 1989 to 2026, and 4,974 eligible late-campaign poll observations for president, governor and mayor from 2012 to 2022 (the Pindograma base, rebuilt in our own code: across 113 matched pollsters, the reconstructed poll counts total 72% of their published counts, and the mean errors correlate at 0.90). Ibope and Ipec, DataPoder360 and PoderData, Atlas Político and AtlasIntel enter as lineages.
2. **A persistence test.** Whether the accuracy of each pollster, relative to rival pollsters in the same contest, repeats across periods. It does so weakly: the Spearman rank correlation of the relative absolute margin error is between 0.06 and 0.38, and the last cutoff (2022) gives 0.06. The relative absolute error per candidate persists more at earlier cutoffs (up to 0.70) and reaches 0.20 at the last.
3. **Verifiable conformity and registered predictions.** Every 2026 round of the aggregate was looked up in the open TSE registry and compared on office, field end date and number of interviews; contractor, margin and confidence are extracted alongside. Of the 40 rows, 34 agree with the registry and 6 differ in the number of interviews (5 of those rounds are in the aggregate). Seven predictions are recorded in [`PREREGISTRATION.md`](PREREGISTRATION.md), dated by the first commit of the repository (23 October 2026); there is no external timestamp, and that file is outside the integrity seal.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-en-dark.svg">
  <img alt="Error of the final poll average for the right-wing candidate, by election (percentage points): First round 2002 −1.78; First round 2006 −6.74; First round 2010 −1.82; First round 2014 −7.18; First round 2018 −5.71; First round 2022 −3.29; Runoff 2002 −2.50; Runoff 2006 −0.90; Runoff 2010 −0.41; Runoff 2014 1.08; Runoff 2018 0.97; Runoff 2022 −0.04" src="assets/brand/chart-en-light.svg" width="100%">
</picture>

## See it work

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Terminal recording: python3 -I make_provenance.py --verify recomputes the seal and prints provenance verified with the chain hash; python3 -I run_all.py rebuilds the results, runs the ten tests and verifies the seal again" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## At a glance

| | |
|---|---|
| Data collected | 23 October 2026 (polls, and the TSE registry file of that day) and 23 December 2026 (official runoff result) |
| 2026 runoff | 38 rounds of 17 pollsters in the aggregate; 40 rounds in the data (see Results) |
| History | final presidential polls 1989 to 2022; 4,974 eligible late-campaign polls 2012 to 2022 |
| Calculation | Python standard library only (3.11+); Pillow is optional, for the cover image |
| Seal | one SHA-256 chain over code, tests, input data and results (numbers normalized to six decimals) |
| Tests | 10 sealed tests of selected published results (`tests/`); the README tests (`tests_readme/`) are outside the seal |
| Licenses | code GPL-3.0-or-later; text, tables and figures CC-BY-4.0 |

## Quick start

```bash
git clone https://github.com/ulissesflores/pesquisas-eleitorais-2026.git
cd pesquisas-eleitorais-2026
python3 -I run_all.py
python3 -m unittest discover -s tests_readme
```

Expected final lines of the third command, `python3 -I run_all.py` (the hash is the `chain_hash` of `output/provenance.json`):

```text
[ok] test_numeros_publicados.py::test_conformidade_tse
[ok] test_numeros_publicados.py::test_texto_do_site
[ok] test_numeros_publicados.py::test_determinismo
provenance verified: <chain_hash of output/provenance.json>
```

## Results

The runoff, as a snapshot of 23 October 2026 (before the result):

| Question | Answer |
|---|---|
| Center of the runoff | 51.0% Flávio against 49.0% Lula: the median of the latest eligible poll collected for each of 17 pollsters (the median of all 38 rounds is 51.1%) |
| Model chance of a Flávio win | 77%: the historical error of averages of polls taken in the seven days before the vote (1.25 points) combined with the bootstrap uncertainty of the median (1.26 points in all), Student t with 6 degrees of freedom, no bias adjustment; 69% with only the 8 pollsters that have 20 or more final polls in 2012 to 2022; 55% if the decline of early October continued; 92% to 62% for other error scales (0.7 to 3.3 points) |
| Did the final first-round polls of 2026 underestimate Flávio? | Of the 12 final polls, 11 are directly comparable, and all 11 recorded him below the official valid-vote share: 10 by more than half a point, Veritá by 0.03, within rounding. Palver published percentages of all votes, not of valid votes. Mean error in his share of the votes for the two leading candidates across all 12 polls: −1.89 points (−2.17 without Palver); in his share of valid votes across the 11 comparable polls: −3.89 points. The same 11 polls missed Lula in both directions: 4 under and 4 over by more than half a point, 3 within half a point |
| Does the runoff repeat the first-round error? | Not in the history: correlation −0.61 between the two errors (n = 6) |
| Does past accuracy predict future accuracy? | Weakly: Spearman 0.06 to 0.38 on the relative margin error |
| Does any pollster always err to the same side? | Suggestive patterns, none conclusive; exploratory, on 12 selected pollsters: relative to rival pollsters, Veritá leaned toward the PT in 0 of 5 election cycles and Paraná in 0 of 4 |

The error of the final poll average for the right-wing candidate, in valid votes and percentage points (negative means
underestimated; polls up to 7 days before the vote; the chart above draws these rows):

| Election | First round | Runoff |
|---|---:|---:|
| 2002 | −1.78 | −2.50 |
| 2006 | −6.74 | −0.90 |
| 2010 | −1.82 | −0.41 |
| 2014 | −7.18 | 1.08 |
| 2018 | −5.71 | 0.97 |
| 2022 | −3.29 | −0.04 |

Of the 40 rounds in `dados/rodadas_2t.csv`, 38 enter the aggregate. One round of Alfa Inteligencia (registry BR-08496/2026) is left out because the report attributes 2,700 interviews to it while the TSE registry says 1,200, and 2,700 is the sample size of another registration; one CNT/MDA round of 2 October is left out because its percentages could not be confirmed in the source. Small sample-size differences between report and registry remain in 5 rounds of the aggregate.

## What is and is not claimed

| Claimed (and tested) | Not claimed |
|---|---|
| The numbers of the tables, recomputable from `dados/` | That the predictions were right: five of the seven were wrong, and the latest polls available by 23 October 2026 from all 17 pollsters overestimated Flávio’s share of the valid votes (December classification in [`PREREGISTRATION.md`](PREREGISTRATION.md); numerical results in `resultados/placar.json`, calculated by `codigo/placar.py`) |
| The historical calibration of the error, from six presidential runoffs | That 77% is a long-run frequency: it is a model-implied conjecture from six elections, built on the error of averages of polls taken in the seven days before the vote and applied to a median of latest polls, and it is the reading of 23 October 2026, not of today |
| No conclusive directional pattern among the 12 pollsters tested by election cycle | Absence of bias in any pollster: not rejecting a null hypothesis does not prove it, and not every pollster was tested |
| Percentages collected on 23 October 2026 and the TSE file of that day are frozen evidence | That the polls can be collected again: reports change and the TSE regenerates its file every day (see [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)) |
| The predictions were recorded in the repository on 23 October 2026 | An external timestamp of that date: there is none, only the dates of the commits |

## Integrity

```bash
python3 -I make_provenance.py --verify
```

One SHA-256 chain seals the code, the tests, the declared input data, the results (numbers normalized to six decimals) and the technical version of the article. `PREREGISTRATION.md`, `make_provenance.py`, the README files, the images in `assets/` and `tests_readme/` are outside the seal (the demo recording prints the chain hash, so it cannot be inside it). Details and limits are in [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Layout

```text
codigo/        scripts (order in run_all.py)
dados/         rounds and series (source URLs in the collected polls); externo/ = reduced TSE copies (rebuilt by codigo/reduz_tse.py) and Pindograma, unchanged except one column removed; both differ from their sources for privacy (docs/privacy-removals.md)
resultados/    JSON/CSV outputs
artigo/        technical version (artigo-v1.md, built from artigo-v1.src.md)
site/          source of the site article and generated material (MDX, chart datasets, cover)
tests/         published numbers as assertions (sealed)
tests_readme/  README art and five-language README locked to the data (outside the seal)
assets/        README art drawn by code (brand/) and the terminal recording (demo/)
docs/          adr/ (decisions), community/ (translated guides), laudos/ (independent audit)
output/        provenance seal
```

## Contributing, security, license

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (report
vulnerabilities privately) · translated guides in [`docs/community/`](docs/community/) · code under
[GPL-3.0-or-later](LICENSES/GPL-3.0.txt); text, tables and figures under [CC BY 4.0](LICENSES/CC-BY-4.0.txt); third-party data
keeps its source licenses, see [`NOTICE`](NOTICE).

## Author

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Website](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Citation

```bibtex
@software{flores_pesquisas_eleitorais_2026,
  author  = {Flores, Carlos Ulisses},
  title   = {Pesquisas eleitorais 2026: acurácia, direção do erro e cenários do 2º turno},
  year    = {2026},
  version = {0.2.0},
  url     = {https://github.com/ulissesflores/pesquisas-eleitorais-2026}
}
```

There is no DOI for this version. Machine-readable metadata: [`CITATION.cff`](CITATION.cff) and [`codemeta.json`](codemeta.json).

## Anchor references

- Mosteller, F., Hyman, H., McCarthy, P. J., Marks, E. S., & Truman, D. B. (1949). *The pre-election polls of 1948* (Bulletin 60). Social Science Research Council.
- Martin, E. A., Traugott, M. W., & Kennedy, C. (2005). A review and proposal for a new measure of poll accuracy. *Public Opinion Quarterly, 69*(3), 342-369. <https://doi.org/10.1093/poq/nfi044>
- Shirani-Mehr, H., Rothschild, D., Goel, S., & Gelman, A. (2018). Disentangling bias and variance in election polls. *Journal of the American Statistical Association, 113*(522), 607-614. <https://doi.org/10.1080/01621459.2018.1448823>
- Jennings, W., & Wlezien, C. (2018). Election polling errors across time and space. *Nature Human Behaviour, 2*(4), 276-283. <https://doi.org/10.1038/s41562-018-0315-6>
- Pindograma (2024). Ranking de institutos de pesquisa. <https://github.com/pindograma/ranking_de_institutos>

---

**Correction, 2026-12-23.** The results table counted all 12 final first-round polls below Flávio's official share. Palver's percentages are of all votes, not of valid votes, so only the other 11 compare directly. The mean error, −3.57 points when it mixed the two bases, is now −3.89. The sealed technical version, [`artigo/artigo-v1.md`](artigo/artigo-v1.md), keeps the old count.
