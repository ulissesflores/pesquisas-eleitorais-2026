# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The reduced copies of the TSE data keep only what the analysis reads and carry no identity data.

Covers the masking in ``codigo/reduz_tse.py`` and checks the two shipped CSV files. Runs with
``python3 -I run_all.py`` (no pytest) or with ``pytest``.
"""

import csv
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "codigo"))
import reduz_tse as R  # noqa: E402

TSE = RAIZ / "dados/externo/tse"


def _lido(nome):
    """Return (header, rows) of a shipped reduced CSV."""
    with open(TSE / R.ARQUIVOS[nome]["saida"], encoding="utf-8", newline="") as fh:
        linhas = list(csv.reader(fh, delimiter=";"))
    return linhas[0], linhas[1:]


def test_mascara_cada_tipo_de_dado_pessoal():
    """Each kind of personal datum is replaced by the fixed marker; plain numbers and year ranges stay."""
    cpf_fmt = ".".join(["123", "456", "789"]) + "-09"
    cpf_cru = "1" * 11
    email = "nome" + chr(64) + "exemplo.org"
    fone_par = "(" + "11" + ") " + "98765" + "-" + "4321"
    fone_fix = "3456" + "-" + "7890"
    texto = f"CPF {cpf_fmt}; id {cpf_cru}; {email}; {fone_par}; tel {fone_fix}"
    saida = R.mascarar(texto)
    for dado in (cpf_fmt, cpf_cru, email, fone_par, fone_fix):
        assert dado not in saida, "dado pessoal sobrou"
    assert saida.count(R.MARCADOR) >= 4
    neutro = "censo 2010-2022, 2.000 entrevistas, margem de 2,2 p.p., confiança de 95%, CNPJ 12.345.678/0001-90"
    assert R.mascarar(neutro) == neutro


def test_colunas_do_reduzido_sao_so_as_lidas():
    """The reduced files hold the join key plus the declared columns, nothing else."""
    for nome, cfg in R.ARQUIVOS.items():
        cab, _ = _lido(nome)
        assert cab == cfg["colunas"], nome
    cab, _ = _lido("contratante")
    assert cab == [R.CHAVE, "NM_CONTRATANTE"]
    for proibida in ("NR_CPF_CNPJ_CONTRATANTE", "NM_ESTATISTICO_RESP", "CD_CONRE"):
        for nome in R.ARQUIVOS:
            assert proibida not in _lido(nome)[0], proibida


def test_reduzido_nao_tem_dado_pessoal_restante():
    """Masking the shipped files again changes nothing: no field still matches a personal-data pattern."""
    for nome in R.ARQUIVOS:
        _, linhas = _lido(nome)
        assert linhas, nome
        for r in linhas:
            for campo in r:
                assert R.mascarar(campo) == campo, nome


def test_zips_oficiais_nao_sao_redistribuidos():
    """Only the reduced CSV files are under dados/externo/tse/."""
    assert sorted(p.name for p in TSE.iterdir()) == sorted(c["saida"] for c in R.ARQUIVOS.values())
