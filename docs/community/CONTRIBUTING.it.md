<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# Come contribuire

[English](../../CONTRIBUTING.md) · [Português (Brasil)](CONTRIBUTING.pt-BR.md) · [Español](CONTRIBUTING.es.md) · **Italiano** · [עברית](CONTRIBUTING.he.md)

Grazie per aver dato un'occhiata. Questo è un repository di ricerca i cui numeri pubblicati sono sigillati, quindi alcune regole differiscono da quelle di un progetto comune.

## Preparazione

```bash
python3 -I run_all.py   # Python 3.11 or 3.12, standard library only
pip install pytest
pip install ruff   # only for the lint step of the gate
```

## Controlli obbligatori

Ogni modifica deve superare tutti i seguenti controlli (gli stessi eseguiti dalla CI):

```bash
python3 -I make_provenance.py --verify && \
python3 -I run_all.py && \
pytest -q && \
ruff check .
```

## Regole

1. **I test verificano risultati pubblicati selezionati.** Se uno di essi cambia, cambia il test e spiega il motivo nella pull request. Una funzionalità nuova (uno script, un controllo, una tabella) arriva con un test in `tests/`, aggiunto nella stessa pull request; la CI esegue la suite a ogni pull request.
2. **Non modificare mai un file congelato.** Congelati: `PREREGISTRATION.md`, `dados/`, `resultados/`, `artigo/artigo-v1.md`, `site/material/`, `codigo/`, `tests/`, `run_all.py`, `output/`. Pubblica ogni correzione in un'errata corrige datata o in una nuova versione, senza modificare l'originale.
3. **Controlla il sigillo prima e dopo la tua modifica** con `python3 -I make_provenance.py --verify`. File sotto il sigillo: 79, registrati in `output/provenance.json`. Sotto il sigillo: `resultados/`, `artigo/artigo-v1.md`, `codigo/`, `tests/`, `run_all.py`. Congelati solo da questa regola, quindi una modifica lì non farebbe fallire il controllo: `PREREGISTRATION.md` (file sigillati: 0 su 1), `dados/` (file sigillati: 24 su 40), `site/material/` (file sigillati: 2 su 5), `output/` (file sigillati: 0 su 2); `.github/` e i file della comunità ne restano fuori; se un file sigillato deve cambiare, dillo nella pull request, perché richiede un nuovo sigillo e una nuova versione.
4. **Nessun dato privato.** Nessun percorso personale, token o indirizzo e-mail privato; l'unica eccezione sono i metadati pubblici dell'autore.
5. **Le decisioni vanno in un ADR** (`docs/adr/`), numerato e datato, mai riscritto.

## Contributi graditi

Un comando della documentazione che fallisce; un controllo di integrità che fallisce su una copia non modificata; un numero pubblicato che non corrisponde al suo output; un problema di dipendenze; un disaccordo scientifico o editoriale, come issue pubblica.

## Pull request

Descrivi in poche righe che cosa è cambiato e perché. Tieni i commit piccoli; i messaggi di commit sono in inglese, all'imperativo, con un titolo di al massimo 50 caratteri. Le modifiche arrivano su `main` solo tramite una pull request che supera i controlli della CI.

Contribuendo accetti che il tuo contributo sia concesso in licenza GPL-3.0-or-later per il codice e CC-BY-4.0 per testo e dati, come indicato in `NOTICE`.

## Sicurezza

Segnala le vulnerabilità in privato; vedi `SECURITY.md`.

La partecipazione è regolata dal [Codice di Condotta](../../CODE_OF_CONDUCT.md).
