# SPDX-License-Identifier: Apache-2.0
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Build the reduced copies of the TSE open data of electoral-poll registrations that this repository ships.

Purpose
    The TSE publishes two archives (poll registrations and poll contractors). This repository does not
    redistribute them: it ships one reduced CSV per archive, with only the columns the analysis reads plus
    the join key, and with identity numbers, telephone numbers and e-mail addresses inside free text replaced
    by the fixed marker ``[removed]``. This script rebuilds those two files from the official archives, so
    anyone can check them against the source.

Inputs
    The two official archives, downloaded from the addresses in ``FONTES`` or given as local paths.
    Each archive is identified by the SHA-256 of the whole zip; ``COPIA_DE_23_10`` holds the digests of
    the copy of 2026-10-23 that the analysis used. The TSE regenerates the archives, so a later download
    can differ; the script says so and still writes the reduced files.

Outputs
    ``dados/externo/tse/pesquisa_eleitoral_2026_BRASIL.reduzido.csv`` and
    ``dados/externo/tse/pesquisa_contratante_2026_BRASIL.reduzido.csv`` (UTF-8, ``;`` separator, every field
    quoted), plus the SHA-256 of each, printed.

How to run
    ``python3 -I codigo/reduz_tse.py`` (downloads), or
    ``python3 -I codigo/reduz_tse.py --eleitoral PATH.zip --contratante PATH.zip``.

Status
    Post hoc data preparation, not a registered step. The masking patterns are the ones in ``PADROES``; the tests
    in ``tests/test_reduz_tse.py`` cover them and check that the shipped files hold no match.

Author
    Carlos Ulisses Flores, ORCID 0000-0002-6034-7765,
    https://github.com/ulissesflores/pesquisas-eleitorais-2026
"""

import argparse
import csv
import hashlib
import io
import re
import sys
import urllib.request
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "dados/externo/tse"
MARCADOR = "[removed]"
FONTES = {
    "eleitoral": "https://cdn.tse.jus.br/estatistica/sead/odsele/pesquisa_eleitoral/pesquisa_eleitoral_2026.zip",
    "contratante": "https://cdn.tse.jus.br/estatistica/sead/odsele/pesquisa_eleitoral/pesquisa_contratante_2026.zip",
}
COPIA_DE_23_10 = {
    "eleitoral": "c16b230b14ec3919b45b496e1f9876933d5e2915e6a77249f013495a43291014",
    "contratante": "66909ed66bc7e6d8866c2bee10621783f0ba9e49deb8d3b56086578fb395b090",
}
CHAVE = "NR_PROTOCOLO_REGISTRO"
# membro do zip, colunas mantidas (a chave de junção vem primeiro) e colunas de texto onde se mascara
ARQUIVOS = {
    "eleitoral": {
        "membro": "pesquisa_eleitoral_2026_BRASIL.csv",
        "saida": "pesquisa_eleitoral_2026_BRASIL.reduzido.csv",
        "colunas": [
            CHAVE,
            "DT_REGISTRO",
            "ST_PESQUISA_PROPRIA",
            "NM_EMPRESA",
            "NM_EMPRESA_FANTASIA",
            "DS_CARGO",
            "DT_INICIO_PESQUISA",
            "DT_FIM_PESQUISA",
            "DT_DIVULGACAO",
            "QT_ENTREVISTADO",
            "DS_METODOLOGIA_PESQUISA",
            "DS_PLANO_AMOSTRAL",
        ],
        "texto_livre": ["DS_METODOLOGIA_PESQUISA", "DS_PLANO_AMOSTRAL", "NM_EMPRESA", "NM_EMPRESA_FANTASIA"],
    },
    "contratante": {
        "membro": "pesquisa_contratante_2026_BRASIL.csv",
        "saida": "pesquisa_contratante_2026_BRASIL.reduzido.csv",
        "colunas": [CHAVE, "NM_CONTRATANTE"],
        "texto_livre": ["NM_CONTRATANTE"],
    },
}
# (?<!\d)/(?!\d): sem pegar pedaço de número maior; intervalos de ano como 2010-2022 não são telefone
PADROES = [
    re.compile(r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+"),
    re.compile(r"(?<!\d)\d{3}\.\d{3}\.\d{3}-\d{2}(?!\d)"),
    re.compile(r"(?<![\d.])\d{11}(?![\d.])"),
    re.compile(r"(?i)\bR\.?G\.?\b[\s:ºo.nN°-]{0,8}[\dXx][\dXx.\-]{4,}"),
    re.compile(r"(?:\+?55\s?)?\(\s?\d{2}\s?\)\s?9?\d{4}[-.\s]?\d{4}"),
    re.compile(r"(?<!\d)(?:\+?55\s?)?\d{2}[\s.-]?9\d{4}[-.\s]?\d{4}(?!\d)"),
    re.compile(r"(?<!\d)\d{2}[\s.-]\d{4}-\d{4}(?!\d)"),
    re.compile(r"(?<!\d)(?!(?:19|20)\d\d-(?:19|20)\d\d)9?\d{4}-\d{4}(?!\d)"),
    re.compile(r"(?i)\b(?:tel|fone|telefone|cel|celular|whats\w*|fax)\b[\s.:]*[\d\s().+-]{8,}"),
]


def mascarar(texto):
    """Replace identity numbers, telephone numbers and e-mail addresses in ``texto`` with ``[removed]``.

    Parameters
    ----------
    texto : str
        A free-text field.

    Returns
    -------
    str
        The same text with every match of ``PADROES`` replaced by ``MARCADOR``.
    """
    for padrao in PADROES:
        texto = padrao.sub(MARCADOR, texto)
    return texto


def sha256(dados):
    """Return the hexadecimal SHA-256 of ``dados`` (bytes)."""
    return hashlib.sha256(dados).hexdigest()


def obter_zip(nome, caminho):
    """Read an official archive from ``caminho`` or download it, and report whether it is the 2026-10-23 copy.

    Parameters
    ----------
    nome : str
        ``"eleitoral"`` or ``"contratante"``.
    caminho : str or None
        Local path of the zip; ``None`` downloads it from ``FONTES``.

    Returns
    -------
    bytes
        The whole zip.
    """
    if caminho:
        dados = Path(caminho).read_bytes()
    else:
        with urllib.request.urlopen(FONTES[nome], timeout=120) as resp:  # noqa: S310 (fixed https address)
            dados = resp.read()
    digest = sha256(dados)
    igual = digest == COPIA_DE_23_10[nome]
    print(f"{nome}: zip sha256 {digest} ({'is' if igual else 'is NOT'} the copy of 2026-10-23)", file=sys.stderr)
    return dados


def reduzir(nome, zip_bytes):
    """Return the bytes of the reduced CSV for one archive.

    Parameters
    ----------
    nome : str
        ``"eleitoral"`` or ``"contratante"``.
    zip_bytes : bytes
        The official archive.

    Returns
    -------
    bytes
        UTF-8 CSV, ``;`` separator, every field quoted, ``\\n`` line ends.
    """
    cfg = ARQUIVOS[nome]
    with zipfile.ZipFile(io.BytesIO(zip_bytes)) as z, z.open(cfg["membro"]) as fh:
        linhas = csv.reader(io.TextIOWrapper(fh, encoding="latin-1"), delimiter=";")
        cab = next(linhas)
        idx = [cab.index(c) for c in cfg["colunas"]]
        livres = {cfg["colunas"].index(c) for c in cfg["texto_livre"]}
        buf = io.StringIO(newline="")
        w = csv.writer(buf, delimiter=";", quoting=csv.QUOTE_ALL, lineterminator="\n")
        w.writerow(cfg["colunas"])
        for r in linhas:
            w.writerow([mascarar(r[i]) if k in livres else r[i] for k, i in enumerate(idx)])
    return buf.getvalue().encode("utf-8")


def main(argv=None):
    """Write the two reduced files and print their SHA-256."""
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--eleitoral", help="local path of pesquisa_eleitoral_2026.zip (default: download)")
    ap.add_argument("--contratante", help="local path of pesquisa_contratante_2026.zip (default: download)")
    a = ap.parse_args(argv)
    SAIDA.mkdir(parents=True, exist_ok=True)
    for nome, caminho in (("eleitoral", a.eleitoral), ("contratante", a.contratante)):
        dados = reduzir(nome, obter_zip(nome, caminho))
        destino = SAIDA / ARQUIVOS[nome]["saida"]
        destino.write_bytes(dados)
        print(f"{destino.relative_to(RAIZ)}  sha256 {sha256(dados)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
