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

## `dados/externo/tse/` (TSE electoral-poll registrations and contractors)

| | Poll registrations | Poll contractors |
|---|---|---|
| Source | https://cdn.tse.jus.br/estatistica/sead/odsele/pesquisa_eleitoral/pesquisa_eleitoral_2026.zip | https://cdn.tse.jus.br/estatistica/sead/odsele/pesquisa_eleitoral/pesquisa_contratante_2026.zip |
| Copy of | 2026-10-23 (the archive's member files are dated that day) | 2026-10-23 |
| SHA-256 of the whole zip | `c16b230b14ec3919b45b496e1f9876933d5e2915e6a77249f013495a43291014` | `66909ed66bc7e6d8866c2bee10621783f0ba9e49deb8d3b56086578fb395b090` |
| Shipped instead | `pesquisa_eleitoral_2026_BRASIL.reduzido.csv`, SHA-256 `ca21fe8dddf7c4315d258f1d780f7521b1fdabcc42764e7c3d4c49b53820e43b` | `pesquisa_contratante_2026_BRASIL.reduzido.csv`, SHA-256 `e4f760e9384bec19fafd27102fb49e11f177e51db0c79726f15686380964484f` |

The two official archives are no longer redistributed. They held, besides the columns the analysis reads, a column
with the contractor's identity number (natural persons included), a column with the name of the responsible
statistician, and several free-text columns. No code here reads those columns.

**What the reduced files keep.** Only the national file (`BRASIL`) is used by the analysis, so only it is kept. From
the registrations: the join key `NR_PROTOCOLO_REGISTRO` and the columns the code reads (`DT_REGISTRO`,
`ST_PESQUISA_PROPRIA`, `NM_EMPRESA`, `NM_EMPRESA_FANTASIA`, `DS_CARGO`, `DT_INICIO_PESQUISA`, `DT_FIM_PESQUISA`,
`DT_DIVULGACAO`, `QT_ENTREVISTADO`, `DS_METODOLOGIA_PESQUISA`, `DS_PLANO_AMOSTRAL`). From the contractors: the key and
`NM_CONTRATANTE`. Inside the free-text columns, identity numbers, telephone numbers and e-mail addresses are replaced by
the fixed marker `[removed]`. The patterns are in `codigo/reduz_tse.py`; `tests/test_reduz_tse.py` checks that the
shipped files hold no match and no other column.

**Check it yourself.** `python3 -I codigo/reduz_tse.py` downloads both archives from the addresses above, prints the
SHA-256 of each and whether it is the copy of 2026-10-23, and writes the two reduced files. The TSE regenerates its
archives, so a later download can differ from the copy used here; with the copy of 2026-10-23 the output is identical
to the shipped files.

**No result changes.** The whole pipeline (`python3 -I run_all.py`) was run before and after: the same stages and the
same published-number tests pass, and every file it writes (`resultados/`, `dados/rodadas_2t_conferidas_tse.csv`,
`output/results*`, `site/`) is byte-identical; only the seal changed, because sealed files changed.

**Scope of the search.** The other files of the Pindograma copy were searched for identity numbers, telephone numbers
and e-mail addresses and the search found nothing in them. Company registration numbers (CNPJ) printed in free text
are kept: they are the registry's public identifiers of companies. Names that a pollster wrote inside the methodology text,
such as that of the responsible statistician, are not masked either: the patterns look for numbers and addresses, not for names.
