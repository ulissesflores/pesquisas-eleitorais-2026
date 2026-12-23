# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Soma os votos por candidato e turno, para governador e presidente, nos arquivos do TSE de 1994 a 2026.

Entrada: brutos/<ano>.zip, os arquivos votacao_candidato_munzona_<ano>.zip de
https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/ (não redistribuídos aqui).
Saída: dados/historico_segundos_turnos.csv. Depois deste, rode historico_tse_corrige_1998.py: em 1998 o arquivo traz
zero na coluna usada aqui para governador, e o Distrito Federal só existe no arquivo nacional.

Uso, a partir da raiz: python3 codigo/historico_tse_extrai.py (precisa dos comandos unzip e grep)
Autor: Carlos Ulisses Flores, https://orcid.org/0000-0002-6034-7765
"""

import csv
import io
import subprocess
import zipfile
import collections
from concurrent.futures import ThreadPoolExecutor

D = "brutos/"


def ano(a):
    z = f"{D}{a}.zip"
    ns = [n for n in zipfile.ZipFile(z).namelist() if n.endswith(".csv") and "BRASIL" not in n]
    ac = collections.Counter()
    meta = {}
    for n in ns:
        cab = subprocess.run(f"unzip -p {z} {n} | head -1", shell=True, capture_output=True).stdout.decode("latin-1").strip()
        h = next(csv.reader([cab], delimiter=";"))
        ix = {c: i for i, c in enumerate(h)}
        out = subprocess.run(
            f"unzip -p {z} {n} | LC_ALL=C grep -a -i -E ';\"(GOVERNADOR|PRESIDENTE)\";'", shell=True, capture_output=True
        ).stdout.decode("latin-1")
        for r in csv.reader(io.StringIO(out), delimiter=";"):
            g = lambda c, r=r, ix=ix: r[ix[c]] if c in ix else ""
            k = (
                a,
                g("DS_CARGO").upper(),
                g("SG_UF") if g("DS_CARGO").upper() == "GOVERNADOR" else "BR",
                g("CD_ELEICAO"),
                g("DS_ELEICAO"),
                g("NM_TIPO_ELEICAO"),
                int(g("NR_TURNO")),
            )
            c = g("SQ_CANDIDATO")
            ac[k + (c,)] += int(g("QT_VOTOS_NOMINAIS"))
            meta[(a, c)] = (g("NM_URNA_CANDIDATO"), g("SG_PARTIDO"), g("DS_SIT_TOT_TURNO"))
    return ac, meta


if __name__ == "__main__":
    w = csv.writer(open("dados/historico_segundos_turnos.csv", "w", encoding="utf-8"))
    w.writerow("ano cargo uf cd_eleicao ds_eleicao tipo turno sq votos nome partido situacao".split())
    with ThreadPoolExecutor(5) as ex:
        for ac, meta in ex.map(ano, [1994, 1998, 2002, 2006, 2010, 2014, 2018, 2022, 2026]):
            for k, v in sorted(ac.items()):
                w.writerow(list(k) + [v] + list(meta[(k[0], k[7])]))
