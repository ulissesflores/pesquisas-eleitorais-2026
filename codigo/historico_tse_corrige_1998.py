# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Troca as linhas de 1998 pelas certas: votos de QT_VOTOS_NOMINAIS_VALIDOS, do arquivo nacional, que inclui o DF.

Em 1998, QT_VOTOS_NOMINAIS vem zerada para governador, e os votos certos estão em QT_VOTOS_NOMINAIS_VALIDOS.

Entradas: brutos/1998.zip e dados/historico_segundos_turnos.csv, gravado por historico_tse_extrai.py.
Saída: o mesmo CSV, com 1998 refeito.

Uso, a partir da raiz: python3 codigo/historico_tse_corrige_1998.py (precisa dos comandos unzip e grep)
Autor: Carlos Ulisses Flores, https://orcid.org/0000-0002-6034-7765
"""

import csv
import io
import subprocess
import collections

Z = "brutos/1998.zip"
N = "votacao_candidato_munzona_1998_BRASIL.csv"
cab = subprocess.run(f"unzip -p {Z} {N} | head -1", shell=True, capture_output=True).stdout.decode("latin-1").strip()
ix = {c: i for i, c in enumerate(next(csv.reader([cab], delimiter=";")))}
out = subprocess.run(
    f"unzip -p {Z} {N} | LC_ALL=C grep -a -i -E ';\"(GOVERNADOR|PRESIDENTE)\";'", shell=True, capture_output=True
).stdout.decode("latin-1")
ac = collections.Counter()
al = collections.Counter()
meta = {}
for r in csv.reader(io.StringIO(out), delimiter=";"):
    g = lambda c, r=r: r[ix[c]]
    cg = g("DS_CARGO").upper()
    k = (
        1998,
        cg,
        g("SG_UF") if cg == "GOVERNADOR" else "BR",
        g("CD_ELEICAO"),
        g("DS_ELEICAO"),
        g("NM_TIPO_ELEICAO"),
        int(g("NR_TURNO")),
        g("SQ_CANDIDATO"),
    )
    n, v = int(g("QT_VOTOS_NOMINAIS")), int(g("QT_VOTOS_NOMINAIS_VALIDOS"))
    ac[k] += v
    al[k] += n
    meta[k] = (g("NM_URNA_CANDIDATO"), g("SG_PARTIDO"), g("DS_SIT_TOT_TURNO"))
dif = [(k[1], k[2], k[6], meta[k][0], al[k], ac[k]) for k in ac if al[k] and al[k] != ac[k]]
print("nominal diferente de válido, sem ser zero:", len(dif), dif[:5])
print("UFs governador 2o turno:", sorted({k[2] for k in ac if k[1] == "GOVERNADOR" and k[6] == 2}))
rows = [r for r in csv.reader(open("dados/historico_segundos_turnos.csv", encoding="utf-8"))]
h, rows = rows[0], [r for r in rows[1:] if r[0] != "1998"]
rows += [list(map(str, k)) + [str(v)] + list(meta[k]) for k, v in sorted(ac.items())]
w = csv.writer(open("dados/historico_segundos_turnos.csv", "w", encoding="utf-8"))
w.writerow(h)
w.writerows(rows)
