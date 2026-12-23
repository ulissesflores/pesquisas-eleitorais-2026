<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 4. Outputs that need large files are sealed, not rebuilt by run_all.py

- Status: accepted
- Date: 2026-12-23

## Context

The second article rests on polling-station files of the electoral court (TSE). They are too large for this repository, and
their scripts need Python 3.12 and packages outside the standard library. `run_all.py` runs in seconds, offline, with the standard library
only, and the CI depends on that.

## Decision

1. `run_all.py` rebuilds only `resultados/virada_historica.json`, which needs one small table kept in `dados/`.
2. The other scripts are published with their outputs. The seal now covers `resultados/*.tsv` and `resultados/*.txt` byte for
   byte, and `tests/test_virada.py` checks the numbers the article prints against them. The test of the benefit increase is
   sealed but has no such check, because the article prints no number from it.
3. `docs/virada.md` gives the address and the SHA-256 of every input file. The files go in `brutos/`, which is not versioned.
4. Two estimates of where the new votes came from are kept. The first follows the plan; the second was written after seeing the
   data and is the one the article cites. `docs/virada.md` says so.

## Alternatives considered

- Keep the TSE files here: rejected, they are gigabytes of public data that the court already serves.
- Download them in the CI: rejected, the court regenerates files, so a passing build could fail with no change here.

## Consequences

- A green CI shows that the outputs are the published ones, not that they were recomputed from the TSE files.
- Whoever wants to recompute them downloads the files and follows `docs/virada.md`.
