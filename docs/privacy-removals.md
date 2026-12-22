# Privacy removals

This repository redistributes third-party files unchanged, with the exceptions listed here. Each entry says what was
removed, why, and how to check the copy against its source. The whole-file digests are published so that the change
can be verified; nothing finer than a whole file is hashed here, on purpose.

## `dados/externo/pindograma_ranking_de_institutos/data/polls/late_polls_2012_2014_2016_2018.csv`

| | |
|---|---|
| Source | https://github.com/pindograma/ranking_de_institutos, commit `c04d197c` (2024-09-23), file `data/polls/late_polls_2012_2014_2016_2018.csv` |
| Removed | the whole column `hirer` (40 columns become 39); the 17,148 data rows and every other column are byte-identical |
| Why | `hirer` is free text copied from the public electoral-poll registrations: the contractor's name and address, and, on some rows, identity numbers, telephone numbers and personal e-mail addresses of natural persons. No code in this repository reads it, so removing it is the smallest change that stops redistributing that data |
| SHA-256 before | `8f7a48949827c0ffd575e6481256d5bdb625a32c13758421b9cee642ae6c31b0` (7,978,031 bytes) |
| SHA-256 after | `dce516b2c8dc1ca5953722cafae55d8a99ddb8b978fdfe7b8a0d63667ea00e23` (6,664,841 bytes) |

**Check it yourself.** Fetch the original from the source above, drop the column `hirer` keeping every other byte
(including quoting and line endings) and compute the SHA-256: it equals the "after" digest. The "before" digest is the
digest of the original file at that commit.

**No result changes.** The whole pipeline (`python3 -I run_all.py`) was run before and after: the same stages and the
same published-number tests pass, and every file it writes (`resultados/`, `output/results`, `site/`) is
byte-identical; only the seal changed, because a file under it changed.

**Scope of the search.** The other files of the Pindograma copy were searched for identity numbers, telephone numbers
and e-mail addresses and the search found nothing in them. The TSE archives under `dados/externo/tse/` are the
official publication, redistributed byte for byte so that they can be checked against the source; their free-text
fields may carry personal data that the TSE itself published, and anyone reusing them should treat them that way.
