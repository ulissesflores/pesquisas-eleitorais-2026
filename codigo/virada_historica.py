# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Com que frequência o segundo colocado do primeiro turno vira a eleição no segundo.

Usa os segundos turnos de governador e presidente de 1994 a 2022 e situa neles o de 2026. As regras foram escritas
antes de abrir os dados: docs/plano-virada-historica.md.

Entrada: dados/historico_segundos_turnos.csv, com os votos por candidato e turno, somados dos arquivos do TSE por
codigo/historico_tse_extrai.py e codigo/historico_tse_corrige_1998.py.
Saída: resultados/virada_historica.json.

Uso: python3 -I codigo/virada_historica.py
Autor: Carlos Ulisses Flores, https://orcid.org/0000-0002-6034-7765
"""

import csv
import json
import math
import statistics
from collections import Counter, defaultdict
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ENTRADA = RAIZ / "dados/historico_segundos_turnos.csv"
SAIDA = RAIZ / "resultados/virada_historica.json"


def ler_disputas(caminho=ENTRADA):
    """Uma entrada por disputa com segundo turno; as que não dão para comparar vão para a segunda lista."""
    votos = defaultdict(lambda: defaultdict(Counter))
    nomes = {}
    with open(caminho, encoding="utf-8") as arquivo:
        for x in csv.DictReader(arquivo):
            suplementar = "Suplem" in x["tipo"] or "Extra" in x["tipo"]
            chave = (int(x["ano"]), x["cargo"], x["uf"], "suplementar" if suplementar else "ordinária")
            votos[chave][int(x["turno"])][x["sq"]] += int(x["votos"])
            nomes[(chave[0], x["sq"])] = x["nome"].strip()
    disputas, fora = [], []
    for chave, turnos in sorted(votos.items()):
        if 2 not in turnos:
            continue
        t1, t2 = turnos[1], {c: v for c, v in turnos[2].items() if v > 0}
        if len(t2) != 2 or any(t1[c] <= 0 for c in t2):
            fora.append(list(chave))
            continue
        lider, segundo = sorted(t2, key=lambda c: -t1[c])
        vantagem = 100 * (t1[lider] - t1[segundo]) / sum(t1.values())
        final = 100 * (t2[lider] - t2[segundo]) / sum(t2.values())
        ganho_lider, ganho_segundo = t2[lider] - t1[lider], t2[segundo] - t1[segundo]
        novos = ganho_lider + ganho_segundo
        disputas.append(
            {
                "ano": chave[0],
                "cargo": chave[1],
                "uf": chave[2],
                "tipo": chave[3],
                "lider": nomes[(chave[0], lider)],
                "segundo": nomes[(chave[0], segundo)],
                "vantagem_1t": vantagem,
                "margem_2t": final,
                "giro": vantagem - final,
                "virou": t2[segundo] > t2[lider],
                "votos_novos": novos,
                "fatia_do_segundo": 100 * ganho_segundo / novos if novos > 0 else None,
            }
        )
    return disputas, fora


def proporcao(casos):
    """Contagem, total e intervalo de Wilson de 95%, em porcentagem."""
    casos = list(casos)
    k, n, z = sum(casos), len(casos), 1.96
    p, d = k / n, 1 + z * z / n
    centro, meio = (p + z * z / 2 / n) / d, z * math.sqrt(p * (1 - p) / n + z * z / 4 / n / n) / d
    return {"casos": k, "de": n, "pct": 100 * p, "ic95": [100 * (centro - meio), 100 * (centro + meio)]}


def curva_de_virada(disputas, vantagem):
    """Regressão logística de virada contra vantagem no primeiro turno, avaliada em `vantagem`."""
    a = b = 0.0
    for _ in range(50):
        g0 = g1 = h00 = h01 = h11 = 0.0
        for d in disputas:
            x = d["vantagem_1t"]
            p = 1 / (1 + math.exp(-a - b * x))
            w, r = p * (1 - p), d["virou"] - p
            g0, g1, h00, h01, h11 = g0 + r, g1 + r * x, h00 + w, h01 + w * x, h11 + w * x * x
        det = h00 * h11 - h01 * h01
        a, b = a + (h11 * g0 - h01 * g1) / det, b + (h00 * g1 - h01 * g0) / det
    erro = math.sqrt((h11 - 2 * vantagem * h01 + vantagem * vantagem * h00) / det)
    pct = lambda z: 100 / (1 + math.exp(-z))  # noqa: E731
    centro = a + b * vantagem
    return {"vantagem": vantagem, "pct": pct(centro), "ic95": [pct(centro - 1.96 * erro), pct(centro + 1.96 * erro)]}


def calcular():
    """Todos os números da comparação histórica."""
    disputas, fora = ler_disputas()
    antes = [d for d in disputas if d["ano"] < 2026]
    atual = next(d for d in disputas if d["ano"] == 2026 and d["cargo"] == "PRESIDENTE")
    fatias = [d["fatia_do_segundo"] for d in antes if d["fatia_do_segundo"] is not None]
    return {
        "base": {"disputas": len(antes), "suplementares": sum(d["tipo"] == "suplementar" for d in antes), "fora": fora},
        "presidente_2026": atual,
        "presidentes_anteriores": [d for d in antes if d["cargo"] == "PRESIDENTE"],
        "virada": {
            "todas": proporcao(d["virou"] for d in antes),
            "ate_3_pontos": proporcao(d["virou"] for d in antes if d["vantagem_1t"] < 3),
            "ate_5_pontos": proporcao(d["virou"] for d in antes if d["vantagem_1t"] < 5),
            "curva_na_vantagem_de_2026": curva_de_virada(antes, atual["vantagem_1t"]),
        },
        "fatia_igual_ou_maior_que_a_de_2026": proporcao(f >= atual["fatia_do_segundo"] for f in fatias),
        "fatia_mediana": statistics.median(fatias),
        "giro_igual_ou_maior_que_o_de_2026": proporcao(d["giro"] >= atual["giro"] for d in antes),
    }


if __name__ == "__main__":
    SAIDA.parent.mkdir(exist_ok=True)
    SAIDA.write_text(json.dumps(calcular(), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"gravado: {SAIDA.relative_to(RAIZ)}")
