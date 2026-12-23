<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-it-dark.svg">
  <img alt="pesquisas-eleitorais-2026: Istantanea 23 ott 2026: mediana 51,0%, probabilità 77% (modello) per Flávio. La media dei sondaggi ha sottostimato la destra in 6 primi turni su 6." src="assets/brand/banner-it-light.svg" width="100%">
</picture>

**La media dei sondaggi finali ha sottostimato la destra al primo turno nelle sei elezioni dal 2002 al 2022; al ballottaggio di quegli anni l'errore tipico è stato di 1,25 punti e il maggiore di 2,5, nel 2002. La direzione dell'errore è variata da un'elezione all'altra. Il 23 ottobre 2026, due giorni prima del ballottaggio, la mediana dei sondaggi dava a Flávio Bolsonaro il 51,0% dei voti validi, e il modello il 77% di probabilità di vittoria. Lula ha vinto con il 51,79%. Delle sette previsioni registrate, una si è avverata, una si è avverata in parte e cinque non si sono avverate.**

[English](README.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Italiano** · [עברית](README.he.md)

![codice: GPL-3.0-or-later](https://img.shields.io/badge/code-GPL--3.0--or--later-0f766e)
![testo e figure: CC BY 4.0](https://img.shields.io/badge/text-CC--BY--4.0-0f766e)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0f766e)
![test: 10](https://img.shields.io/badge/tests-10_passing-0f766e)
![riproducibile: catena SHA-256](https://img.shields.io/badge/reproducible-SHA--256_chain-0f766e)
![sondaggi raccolti il 2026-10-23](https://img.shields.io/badge/polls%20collected-2026--10--23-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18555/badge)](https://www.bestpractices.dev/projects/18555)

</div>

> [!IMPORTANT]
> **Risultato.** Il 23 ottobre 2026, due giorni prima del ballottaggio, la mediana dell'ultimo sondaggio ammissibile raccolto
> per ciascuno dei 17 istituti dava a Flávio Bolsonaro il 51,0% dei voti validi. Applicando a quella mediana
> l'errore storico delle medie dei sondaggi finali nei sei ballottaggi presidenziali dal 2002 al 2022 (1,25 punti
> percentuali), il modello gli attribuiva il 77% di probabilità di vittoria con le ipotesi centrali (dal 55% al
> 79% tra gli scenari del modello centrale senza correzione di bias): favorito, con molta incertezza. Al primo turno, la
> media dei sondaggi finali ha sottostimato il candidato di destra in tutte e sei le elezioni dal 2002 al 2022; al ballottaggio,
> l'errore storico medio è stato di −0,30 punti percentuali (errore standard 0,54, 4 elezioni su 6 con
> segno negativo), senza prove conclusive di un bias direzionale.

> [!WARNING]
> **Una fotografia datata, non la lettura di oggi.** La previsione originale per il ballottaggio del 2026 riflette i sondaggi disponibili il
> 23 ottobre 2026. Questo repository è stato creato in quella data, prima del voto, e la previsione originale è rimasta invariata: il risultato e la verifica
> delle sette previsioni sono in [`PREREGISTRATION.md`](PREREGISTRATION.md). L'analisi storica e il confronto
> tra istituti fino al 2022 non dipendono da quella data.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-it-dark.svg">
  <img alt="51,0% ballottaggio: mediana di Flávio nei voti validi, sondaggio più recente di ciascuno dei 17 istituti; 77% probabilità di Flávio secondo il modello, scenario centrale; da 55% a 79% in altri centri, senza correzione di bias; 6/6 primi turni, dal 2002 al 2022, in cui la media dei sondaggi finali ha sottostimato la destra; 1,25 pp errore tipico (RMS) della media dei sondaggi nei sei ballottaggi presidenziali, dal 2002 al 2022" src="assets/brand/cards-it-light.svg" width="100%">
</picture>

Articolo, solo in portoghese: <https://ulissesflores.com/artigos/pesquisas-eleitorais-2026>. Versione tecnica, anch'essa in portoghese:
[`artigo/artigo-v1.md`](artigo/artigo-v1.md).

Questo repository contiene i dati e il codice di uno studio sull'accuratezza dei sondaggi presidenziali brasiliani, sulla direzione dei loro errori e su ciò che i sondaggi dicevano prima del ballottaggio del 2026: i sondaggi finali presidenziali dal 1989 al 2026, 4.974 osservazioni ammissibili di sondaggi di fine campagna per presidente, governatore e sindaco dal 2012 al 2022 (primo turno fino a 21 giorni e ballottaggio fino a 14 giorni prima del voto), le 38 rilevazioni del ballottaggio 2026 verificate nel registro del Tribunale Superiore Elettorale (TSE), il codice che ricalcola ogni tabella e test che verificano risultati pubblicati selezionati. Il testo dello studio è in `artigo/`, in portoghese; il codice, le colonne dei dati e i commenti mantengono quella lingua.

## Che cosa aggiunge questo repository

1. **Una base lunga e aperta, con linee di discendenza.** Sondaggi finali presidenziali dal 1989 al 2026 e 4.974 osservazioni ammissibili di sondaggi di fine campagna per presidente, governatore e sindaco dal 2012 al 2022 (la base di Pindograma, rifatta con codice proprio: su 113 istituti abbinati, i conteggi dei sondaggi ricostruiti sommano il 72% dei conteggi pubblicati, e gli errori medi hanno correlazione 0,90). Ibope e Ipec, DataPoder360 e PoderData, Atlas Político e AtlasIntel entrano come linee di discendenza.
2. **Un test di persistenza.** Se l'accuratezza di ciascun istituto, rispetto ai concorrenti nella stessa competizione, si ripete tra periodi. Si ripete poco: la correlazione di rango di Spearman dell'errore assoluto relativo del margine sta tra 0,06 e 0,38, e l'ultimo taglio (2022) dà 0,06. L'errore assoluto relativo per candidato persiste di più nei tagli precedenti (fino a 0,70) e arriva a 0,20 nell'ultimo.
3. **Conformità verificabile e previsioni registrate.** Ogni rilevazione 2026 dell'aggregato è stata cercata nel dato aperto di registro del TSE e confrontata per carica, data di fine rilevazione e numero di interviste; committente, margine e confidenza sono estratti insieme. Delle 40 righe, 34 coincidono con il registro e 6 differiscono nel numero di interviste (5 di quelle rilevazioni sono nell'aggregato). Sette previsioni sono in [`PREREGISTRATION.md`](PREREGISTRATION.md), datate dal primo commit del repository (23 ottobre 2026); non c'è marca temporale esterna, e quel file è fuori dal sigillo di integrità.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-it-dark.svg">
  <img alt="Errore della media dei sondaggi finali per il candidato di destra, per elezione (punti percentuali): Primo turno 2002 −1,78; Primo turno 2006 −6,74; Primo turno 2010 −1,82; Primo turno 2014 −7,18; Primo turno 2018 −5,71; Primo turno 2022 −3,29; Ballottaggio 2002 −2,50; Ballottaggio 2006 −0,90; Ballottaggio 2010 −0,41; Ballottaggio 2014 1,08; Ballottaggio 2018 0,97; Ballottaggio 2022 −0,04" src="assets/brand/chart-it-light.svg" width="100%">
</picture>

## Guardalo in azione

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Registrazione del terminale: python3 -I make_provenance.py --verify ricalcola il sigillo e mostra provenance verified con l'hash della catena; python3 -I run_all.py riproduce i risultati, esegue i dieci test e verifica di nuovo il sigillo" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## In breve

| | |
|---|---|
| Dati raccolti | 23 ottobre 2026 (sondaggi e il file di registro del TSE di quel giorno) e 23 dicembre 2026 (risultato ufficiale del ballottaggio) |
| Ballottaggio 2026 | 38 rilevazioni di 17 istituti nell'aggregato; 40 rilevazioni nei dati (vedi Risultati) |
| Storia | sondaggi finali presidenziali dal 1989 al 2022; 4.974 sondaggi ammissibili di fine campagna dal 2012 al 2022 |
| Calcolo | solo la libreria standard di Python (3.11+); Pillow è facoltativo, per l'immagine di copertina |
| Sigillo | una catena SHA-256 su codice, test, dati di input e risultati (numeri normalizzati a sei decimali) |
| Test | 10 test sigillati di risultati pubblicati selezionati (`tests/`); i test del README (`tests_readme/`) sono fuori dal sigillo |
| Licenze | codice GPL-3.0-or-later; testo, tabelle e figure CC-BY-4.0 |

## Avvio rapido

```bash
git clone https://github.com/ulissesflores/pesquisas-eleitorais-2026.git
cd pesquisas-eleitorais-2026
python3 -I run_all.py
python3 -m unittest discover -s tests_readme
```

Ultime righe attese del terzo comando, `python3 -I run_all.py` (l'hash è il `chain_hash` di `output/provenance.json`):

```text
[ok] test_numeros_publicados.py::test_conformidade_tse
[ok] test_numeros_publicados.py::test_texto_do_site
[ok] test_numeros_publicados.py::test_determinismo
provenance verified: <chain_hash di output/provenance.json>
```

## Risultati

Il ballottaggio, come istantanea del 23 ottobre 2026 (prima del risultato):

| Domanda | Risposta |
|---|---|
| Centro del ballottaggio | 51,0% Flávio contro 49,0% Lula: la mediana dell'ultimo sondaggio ammissibile raccolto per ciascuno dei 17 istituti (la mediana di tutte le 38 rilevazioni è 51,1%) |
| Probabilità di vittoria di Flávio secondo il modello | 77%: l'errore storico delle medie dei sondaggi svolti nei sette giorni precedenti il voto (1,25 punti) combinato con l'incertezza bootstrap della mediana (1,26 punti in tutto), t di Student con 6 gradi di libertà, senza correzione di bias; 69% solo con gli 8 istituti che hanno 20 o più sondaggi finali nel 2012-2022; 55% se il calo di inizio ottobre fosse continuato; dal 92% al 62% per altre scale di errore (da 0,7 a 3,3 punti) |
| I sondaggi finali del primo turno del 2026 hanno sottostimato Flávio? | Dei 12 sondaggi finali, 11 permettono un confronto diretto, e tutti gli 11 gli attribuivano meno della percentuale ufficiale di voti validi: 10 per più di mezzo punto, Veritá per 0,03, entro l'arrotondamento. Palver ha pubblicato percentuali sul totale dei voti, non sui voti validi. Errore medio della sua percentuale tra i due candidati principali, nei 12: −1,89 punti (−2,17 senza Palver); della sua percentuale di voti validi, negli 11: −3,89 punti. Gli stessi 11 hanno sbagliato su Lula nei due sensi: 4 sotto e 4 sopra di oltre mezzo punto, 3 entro mezzo punto |
| Il ballottaggio ripete l'errore del primo turno? | Non nei dati storici: correlazione −0,61 tra i due errori (n = 6) |
| L'accuratezza passata prevede quella futura? | Poco: Spearman da 0,06 a 0,38 sull'errore relativo del margine |
| Qualche istituto sbaglia sempre dalla stessa parte? | Emergono alcuni indizi, nessuno conclusivo; analisi esplorativa su 12 istituti selezionati: rispetto ai concorrenti, Veritá si è inclinato verso il PT in 0 cicli elettorali su 5 e Paraná in 0 su 4 |

L'errore della media dei sondaggi finali per il candidato di destra, in voti validi e punti percentuali (negativo significa
sottostimato; sondaggi fino a 7 giorni prima del voto; il grafico qui sopra rappresenta queste righe):

| Elezione | Primo turno | Ballottaggio |
|---|---:|---:|
| 2002 | −1,78 | −2,50 |
| 2006 | −6,74 | −0,90 |
| 2010 | −1,82 | −0,41 |
| 2014 | −7,18 | 1,08 |
| 2018 | −5,71 | 0,97 |
| 2022 | −3,29 | −0,04 |

Delle 40 rilevazioni in `dados/rodadas_2t.csv`, 38 entrano nell'aggregato. Una rilevazione di Alfa Inteligencia (registro BR-08496/2026) è esclusa perché il rapporto le attribuisce 2.700 interviste mentre il registro del TSE dice 1.200, e 2.700 è la dimensione del campione di un'altra registrazione; una rilevazione di CNT/MDA del 2 ottobre è esclusa perché le sue percentuali non hanno potuto essere confermate nella fonte. Piccole differenze di campione tra rapporto e registro restano in 5 rilevazioni dell'aggregato.

## Che cosa si afferma e che cosa no

| Affermato (e testato) | Non affermato |
|---|---|
| I numeri delle tabelle, ricalcolabili a partire da `dados/` | Che le previsioni si siano avverate: cinque su sette non si sono avverate, e gli ultimi sondaggi di tutti e 17 gli istituti disponibili al 23 ottobre 2026 hanno sovrastimato la quota di voti validi di Flávio (classificazione di dicembre in [`PREREGISTRATION.md`](PREREGISTRATION.md); risultati numerici in `resultados/placar.json`, calcolati da `codigo/placar.py`) |
| La calibrazione storica dell'errore, da sei ballottaggi presidenziali | Che il 77% sia una frequenza di lungo periodo: è una congettura implicata dal modello, da sei elezioni, costruita sull'errore delle medie dei sondaggi svolti nei sette giorni precedenti il voto e applicata a una mediana degli ultimi sondaggi, ed è la lettura del 23 ottobre 2026, non quella di oggi |
| Nessuno schema direzionale conclusivo tra i 12 istituti valutati per ciclo elettorale | L'assenza di bias in qualsiasi istituto: non rigettare un'ipotesi nulla non la dimostra, e non tutti gli istituti sono stati testati |
| Le percentuali raccolte il 23 ottobre 2026 e il file del TSE di quel giorno sono prove conservate senza modifiche | Che i sondaggi possano essere raccolti di nuovo: i rapporti cambiano e il TSE rigenera il file ogni giorno (vedi [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)) |
| Le previsioni sono state registrate nel repository il 23 ottobre 2026 | Una marca temporale esterna di quella data: non esiste, solo le date dei commit |

## Integrità

```bash
python3 -I make_provenance.py --verify
```

Una catena SHA-256 sigilla il codice, i test, i dati di input dichiarati, i risultati (numeri normalizzati a sei decimali) e la versione tecnica dell'articolo. `PREREGISTRATION.md`, `make_provenance.py`, i file README, le immagini in `assets/` e `tests_readme/` sono fuori dal sigillo (la registrazione della dimostrazione mostra l'hash della catena, quindi non può esserne dentro). Dettagli e limiti in [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Struttura

```text
codigo/        script (ordine in run_all.py)
dados/         rilevazioni e serie (URL di fonte nei sondaggi raccolti); externo/ = copie ridotte del TSE (rifatte da codigo/reduz_tse.py) e Pindograma, senza modifiche tranne una colonna rimossa; entrambi differiscono dalla fonte per privacy (docs/privacy-removals.md)
resultados/    output JSON/CSV
artigo/        versione tecnica (artigo-v1.md, costruita da artigo-v1.src.md)
site/          sorgente dell'articolo del sito e materiale generato (MDX, dataset dei grafici, copertina)
tests/         numeri pubblicati come asserzioni (sigillato)
tests_readme/  grafica del README e README in cinque lingue bloccati ai dati (fuori dal sigillo)
assets/        grafica del README disegnata da codice (brand/) e registrazione del terminale (demo/)
docs/          adr/ (decisioni), community/ (guide tradotte), laudos/ (audit indipendente)
output/        sigillo di provenienza
```

## Come contribuire, sicurezza, licenza

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (segnala le
vulnerabilità in privato) · guide tradotte in [`docs/community/`](docs/community/) · codice sotto
[GPL-3.0-or-later](LICENSES/GPL-3.0.txt); testo, tabelle e figure sotto [CC BY 4.0](LICENSES/CC-BY-4.0.txt); i dati di terzi
mantengono le licenze di origine, vedi il [`NOTICE`](NOTICE).

## Autore

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Sito web](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Come citare

```bibtex
@software{flores_pesquisas_eleitorais_2026,
  author  = {Flores, Carlos Ulisses},
  title   = {Pesquisas eleitorais 2026: acurácia, direção do erro e cenários do 2º turno},
  year    = {2026},
  version = {0.2.0},
  url     = {https://github.com/ulissesflores/pesquisas-eleitorais-2026}
}
```

Questa versione non ha un DOI. Metadati leggibili da macchina: [`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

## Riferimenti fondamentali

- Mosteller, F., Hyman, H., McCarthy, P. J., Marks, E. S., & Truman, D. B. (1949). *The pre-election polls of 1948* (Bulletin 60). Social Science Research Council.
- Martin, E. A., Traugott, M. W., & Kennedy, C. (2005). A review and proposal for a new measure of poll accuracy. *Public Opinion Quarterly, 69*(3), 342-369. <https://doi.org/10.1093/poq/nfi044>
- Shirani-Mehr, H., Rothschild, D., Goel, S., & Gelman, A. (2018). Disentangling bias and variance in election polls. *Journal of the American Statistical Association, 113*(522), 607-614. <https://doi.org/10.1080/01621459.2018.1448823>
- Jennings, W., & Wlezien, C. (2018). Election polling errors across time and space. *Nature Human Behaviour, 2*(4), 276-283. <https://doi.org/10.1038/s41562-018-0315-6>
- Pindograma (2024). Ranking de institutos de pesquisa. <https://github.com/pindograma/ranking_de_institutos>

---

**Correzione, 2026-12-23.** La tabella dei risultati contava tutti i 12 sondaggi finali del primo turno sotto la percentuale ufficiale di Flávio. Le percentuali di Palver sono sul totale dei voti, non sui voti validi: solo gli altri 11 si confrontano direttamente. L'errore medio, −3,57 con le basi mescolate, ora è −3,89. La versione tecnica sigillata, [`artigo/artigo-v1.md`](artigo/artigo-v1.md), mantiene il conteggio precedente.
