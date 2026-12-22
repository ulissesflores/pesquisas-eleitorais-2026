<!--
SPDX-License-Identifier: CC-BY-4.0
SPDX-FileCopyrightText: 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
-->

# 3. README art and five-language README drawn from the data; numbers locked by tests

- Status: accepted
- Date: 2026-12-22

## Context

The README of this repository stated, in the present tense, that one candidate "is the favorite" in a runoff that has since
taken place, and it described its central number ("51.0% at the median of 38 rounds") in a way the data does not support: 51.0% is
the median of the last poll of each of 17 pollsters, while the median of all 38 rounds is 51.1%. The repository does not measure
the result of the runoff, so the text must present the 2026 runoff as what it is, a snapshot of the polls on 23 October 2026, and
must keep saying that the verdict of the registered predictions is empty. The README also had no art, no recording and one
language, and every figure in it was typed by hand.

## Decision

1. The README is in English (`README.md`) with Portuguese (Brazil), Spanish, Italian and Hebrew editions. The first paragraph
   and a warning callout date the 2026 runoff to 23 October 2026 and say that the repository does not hold the result.
2. The banner, the four finding cards and the diverging error chart are drawn by `assets/brand/make_brand.py`, which reads
   `resultados/*.json`, in five languages and two themes. It writes `assets/brand/facts.json`, rounded to six places as the seal
   does, so the facts hold on macOS and on Linux. Cards carry the headline findings that are not exploratory; the pollster
   patterns (Veritá, Paraná) stay in the text, labelled exploratory.
3. The numbers of the five README files are read from the data by `readme_values()` in `tests_readme/test_brand_numbers.py`. That
   test locks `facts.json`, every picture byte for byte, each number formatted for its language in each README, the alt text of
   each picture, the dated-snapshot framing, and the structural parity of the five files.
4. The test lives in `tests_readme/`, not in `tests/`: `make_provenance.py` seals `tests/*.py`, and a README test is presentation, not
   analysis. CI gets one step that runs the folder. Nothing sealed changes, and `python3 -I make_provenance.py --verify` prints
   the same chain hash before and after this change.
5. The terminal recordings in `assets/demo/` print the chain hash, so they stay outside the seal and are recorded last.
6. The article exists only in Portuguese (the pages of the other languages on the site carry a translated title and summary over
   the Portuguese text), so all five READMEs link the Portuguese article and say so.
7. Each claim is worded at the strength the data supports. "Polls underestimated the right in 6 of 6 first rounds" became "the
   average of the final polls underestimated the right" (three individual polls of 39 were not below the result); the 77% is
   called a model chance and its inputs are named (the historical error of seven-day averages applied to a median of the latest
   polls, plus the bootstrap uncertainty of that median); "the runoff error has no direction" became "no conclusive evidence of a
   directional bias" (four of six runoffs were negative, the mean is -0.30 with standard error 0.54). The wording was checked
   against the result files by recomputation and by independent readers of each language.

## Alternatives considered

- Putting the README test in `tests/`: rejected, it would change a sealed file and the chain hash printed in the recording.
- Correcting `README.md` only: rejected, the other editions and the art would keep the same typed numbers with no test behind them.
- Leaving the opening sentence as it was and adding a date: rejected, the sentence stated a favorite as a present fact.
- Linking the translated site pages as article editions: rejected, their text is Portuguese.

## Consequences

- A change to a result file that moves a published number fails `tests_readme/` until the art and the five READMEs are regenerated.
- A translation edit that changes a number or a link target fails the parity test; the English file is the reference.
- `CITATION.cff`, `codemeta.json`, `.zenodo.json` and `REPRODUCIBILITY.md` are still in Portuguese and were not touched.
- The error of the final poll average for 2014 (1.085) is printed as 1.08 by Python's rounding of the binary value; a reader who
  rounds half up gets 1.09.
