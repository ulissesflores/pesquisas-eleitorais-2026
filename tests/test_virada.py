# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Trava os números publicados em https://ulissesflores.com/artigos/virada-segundo-turno-2026.

Os históricos são recalculados; os que dependem dos arquivos grandes do TSE são lidos de resultados/.

Uso: python3 -I tests/test_virada.py
"""

import csv
import json
import re
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "codigo"))

import virada_historica as V  # noqa: E402

R = V.calcular()


def test_base():
    """111 disputas, duas suplementares; só o Piauí de 1998 fica fora."""
    assert R["base"] == {"disputas": 111, "suplementares": 2, "fora": [[1998, "GOVERNADOR", "PI", "ordinária"]]}


def test_viradas():
    """29 de 111 no total; 12 de 23 com vantagem de até 3 pontos."""
    v = R["virada"]
    assert [(v[k]["casos"], v[k]["de"]) for k in ("todas", "ate_3_pontos")] == [(29, 111), (12, 23)]


def test_presidente_2026():
    """Vantagem de 1,9 ponto, 14,1 milhões de votos novos e 73,6% deles para o segundo colocado."""
    p = R["presidente_2026"]
    assert (round(p["vantagem_1t"], 1), round(p["votos_novos"] / 1e6, 1), round(p["fatia_do_segundo"], 1)) == (1.9, 14.1, 73.6)
    assert p["virou"] and not any(d["virou"] for d in R["presidentes_anteriores"])
    assert min(d["vantagem_1t"] for d in R["presidentes_anteriores"]) > p["vantagem_1t"]


def test_fatia():
    """20 de 111 com fatia igual ou maior; a maior entre presidentes era a de 2022, 69,8%."""
    f = R["fatia_igual_ou_maior_que_a_de_2026"]
    assert (f["casos"], f["de"]) == (20, 111)
    maior = max(R["presidentes_anteriores"], key=lambda d: d["fatia_do_segundo"])
    assert (maior["ano"], round(maior["fatia_do_segundo"], 1)) == (2022, 69.8)


def arredonda(x):
    """Seis casas nos números, para a conta valer em qualquer sistema."""
    if isinstance(x, dict):
        return {k: arredonda(v) for k, v in x.items()}
    if isinstance(x, list):
        return [arredonda(v) for v in x]
    return round(x, 6) if isinstance(x, float) else x


def test_resultado_gravado():
    """O JSON gravado em resultados/ é, inteiro, o que o código produz."""
    gravado = json.loads((RAIZ / "resultados/virada_historica.json").read_text(encoding="utf-8"))
    assert arredonda(gravado) == arredonda(R)


def taxa_para_lula(nome):
    """Fração dos eleitores de Renan Santos (r) e de Caiado (h) que a conta atribui a Lula, no país."""
    with open(RAIZ / "resultados" / nome, encoding="utf-8") as arquivo:
        linhas = [x for x in csv.DictReader(arquivo, delimiter="\t") if x["uf"] == "BR"]
    for origem in "lfcrhjoba":
        soma = sum(float(x["taxa"]) for x in linhas if x["origem"] == ("bn" if origem == "b" else origem))
        assert abs(soma - 1) < 1e-6, origem
    return {x["origem"]: round(100 * float(x["taxa"])) for x in linhas if x["destino"] == "l" and x["origem"] in "rh"}


def test_origem():
    """Um terço de Caiado e perto de 40% de Renan Santos; só com seções de tamanho constante, 34% e 41%."""
    assert taxa_para_lula("virada_origem.tsv") == {"r": 39, "h": 33}
    assert taxa_para_lula("virada_origem_constante.tsv") == {"r": 41, "h": 34}


def test_primeira_conta():
    """A conta prevista no plano dava 45% e 50%, com as taxas de Caiado somando 113%."""
    texto = (RAIZ / "resultados/virada_origem_primeira.txt").read_text(encoding="utf-8")
    taxas = {
        p[0]: [float(v) for v in " ".join(p[2:]).strip("[]").split()]
        for p in (x.split() for x in texto.splitlines())
        if p and p[0] in ("caiado", "renan")
    }
    assert [round(100 * taxas[c][0]) for c in ("caiado", "renan")] == [45, 50]
    assert round(100 * sum(taxas["caiado"])) == 113


def test_urna_e_folha():
    """Ganho entre 6,3 e 6,6 pontos nos quatro modelos; nenhuma seção com mais votos que aptos; folha de 13,04 e 15,06 bi."""
    texto = (RAIZ / "resultados/virada_testes_secao.txt").read_text(encoding="utf-8")
    ganhos = [float(x.split()[4]) for x in texto.splitlines() if " UE 20" in x]
    assert len(ganhos) == 4 and 6.3 < min(ganhos) and max(ganhos) < 6.6
    detalhe = texto.split("--- detalhe 2026")[1].split("---")[0].splitlines()
    aptos = [x.split() for x in detalhe if x[:1].isdigit()]
    assert len(aptos) == 4 and all(float(x[5]) == 0 for x in aptos)
    folha = (RAIZ / "resultados/virada_beneficios.txt").read_text(encoding="utf-8")
    assert "PBF total set 13.04 bi, out 15.06 bi" in folha


def test_comparecimento():
    """Os números de comparecimento contra voto que docs/virada.md traz, dos dois anos."""
    texto = (RAIZ / "resultados/virada_comparecimento.txt").read_text(encoding="utf-8")
    anos = dict(zip(("2022", "2026"), re.split(r"^--- .*$", texto, flags=re.M)[1:], strict=True))

    def numeros(padrao):
        return [float(re.search(padrao, anos[ano], re.M)[1]) for ano in ("2022", "2026")]

    margem = r"^%s +margem de Lula +inclinação=(\S+)"
    recorte = r"^%s +\d+ seções inclinação=(\S+)"
    nivel = r"^%s +inclinação=(\S+)"
    assert numeros(margem % "país") == [0.057, 0.171]
    assert numeros(margem % "na zona") == [0.161, 0.161]
    assert numeros(recorte % "zona só") == [0.155, 0.172]
    assert numeros(recorte % "na zona, sem mudança") == [0.186, 0.169]
    assert numeros(nivel % "país") == [-0.243, 0.138]
    assert numeros(nivel % "na zona") == [-0.141, -0.121]
    assert numeros(r"99% ou mais: (\d+)") == [3, 19]
    assert numeros(r"^ +1 +\S+ +(\S+)$")[1] == 3.51 and numeros(r"^ +10 +\S+ +(\S+)$")[1] == 5.53


if __name__ == "__main__":
    for nome, teste in sorted(globals().items()):
        if nome.startswith("test_"):
            teste()
            print(f"[ok] {nome}")
