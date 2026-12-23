# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""The README art and the five README files carry the published numbers, and only those.

Purpose
-------
Locks three things: (1) ``assets/brand/facts.json`` and every picture are what
``assets/brand/make_brand.py`` produces from ``resultados/*.json`` today; (2) each of the five
README files prints the numbers of ``readme_values()``, formatted for its language, and
presents the 2026 runoff as the snapshot of 23 October 2026 (never as a result); (3) the five
files are structurally equal (same numbers, same link targets, same sections, tables and
pictures), so a translation does not drift in these. Words around a
number, such as "below" or a candidate's name, are not checked.

This folder is outside the provenance seal on purpose: ``tests/*.py`` is sealed, and the
README and its art are presentation, not analysis.

How to run
----------
``python3 -m unittest discover -s tests_readme`` from the repository root (standard library only).

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/pesquisas-eleitorais-2026
"""

from __future__ import annotations

import ast
import csv
import importlib.util
import json
import re
import unittest
import warnings
from collections import Counter
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
BRAND = RAIZ / "assets" / "brand"
RES = RAIZ / "resultados"
LANGS = {
    "en": "README.md",
    "pt-BR": "README.pt-BR.md",
    "es": "README.es.md",
    "it": "README.it.md",
    "he": "README.he.md",
}
THEMES = ("light", "dark")


def _load(name: str, path: Path):
    """Import a Python file by path without running its ``__main__`` block."""
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ResourceWarning)  # the sealed scripts leave their CSV handles to the GC
        spec.loader.exec_module(module)
    return module


mb = _load("make_brand", BRAND / "make_brand.py")
NUM = re.compile(r"(?:(?<!\w)[−+-])?\d+(?:[.,]\d+)*")
ALVO = re.compile(r'(?:src|srcset|href)="([^"]+)"|\]\(([^)\s]+)\)')


def _json(nome: str) -> dict:
    """Read one JSON file of ``resultados/``."""
    return json.loads((RES / nome).read_text(encoding="utf-8"))


def readme_values() -> dict[str, tuple[float, int]]:
    """Return every number the README prints, as ``name -> (value, decimals)``, read from the data.

    The README templates (kept outside the repository) only carry ``{{name}}`` fields; the
    values come from here, so no figure of the text is typed by hand.
    """
    f = mb.measure()
    prob = _json("probabilidade.json")
    rank = _json("ranking_2012_2022.json")
    acc = _json("acuracia_1t_2026.json")
    casa = _json("vies_casa_por_ciclo.json")
    p20 = next(
        c["P_t"]
        for c in prob["cenarios"]
        if c["centro"].startswith("mediana dos institutos com >=20") and c["rotulo_vies"] == "sem viés"
    )
    probabilidade = _load("probabilidade", RAIZ / "codigo" / "probabilidade.py")
    with (RAIZ / "dados" / "rodadas_2t.csv").open(encoding="utf-8") as fh:
        n_rows = sum(1 for _ in csv.DictReader(fh))
    n_tests = sum(
        isinstance(n, ast.FunctionDef) and n.name.startswith("test_")
        for arq in sorted((RAIZ / "tests").glob("test_*.py"))
        for n in ast.parse(arq.read_text(encoding="utf-8")).body
    )
    em = [x["spearman"] for x in rank["persist_rel_em"]]
    m3 = [x["spearman"] for x in rank["persist_rel_m3"]]
    tiny = [x for x in acc["ultima_por_instituto"] if abs(x["erro_flavio"]) < 0.1]
    assert sorted(x["instituto"] for x in tiny) == ["Palver", "Veritá"]
    sens = {float(k): v for k, v in prob["sensibilidade_sigma_no_centro"].items()}
    modelo = _load("modelo_2t", RAIZ / "codigo" / "modelo_2t.py")
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ResourceWarning)  # the sealed loader leaves its CSV open
        in_aggregate = {r["reg"] for r in modelo.carrega()}
    with (RAIZ / "dados" / "rodadas_2t_conferidas_tse.csv").open(encoding="utf-8") as fh:
        conf = list(csv.DictReader(fh))
    differ = [c for c in conf if c["status"].startswith("DIVERGE")]
    sub, over, hit = acc["lula_sub_sobre_acerto"]
    v, p = casa["Veritá"], casa["Paraná Pesquisas"]
    out = {
        "tests": (n_tests, 0),
        "median": (f["median"], 1),
        "official_lula": (f["official_lula"], 2),
        "median_error": (f["median_error"], 2),
        "median_all": (f["median_all_rounds"], 1),
        "lula": (100 - f["median"], 1),
        "p": (f["p_central"] * 100, 0),
        "pmin": (f["p_min"] * 100, 0),
        "pmax": (f["p_max"] * 100, 0),
        "p20": (p20 * 100, 0),
        "n_long": (len(probabilidade.HISTORICO_LONGO), 0),
        "dof": (prob["gl_t"], 0),
        "rms": (f["rms_runoff"], 2),
        "bias": (f["runoff_bias"], 2),
        "se": (f["runoff_bias_se"], 2),
        "n_rounds": (f["n_rounds"], 0),
        "n_pollsters": (f["n_pollsters"], 0),
        "n_rows": (n_rows, 0),
        "n_final": (f["final_polls_2026"], 0),
        "n_years": (len(f["years"]), 0),
        "polls_db": (rank["n_pesquisas"], 0),
        "cov_pg": (rank["validacao_pindograma"]["cobertura_pesquisas"] * 100, 0),
        "corr_pg": (rank["validacao_pindograma"]["corr_erro_medio"], 2),
        "sp_lo": (min(em), 2),
        "sp_hi": (max(em), 2),
        "m3_lo": (min(m3), 2),
        "m3_hi": (max(m3), 2),
        "sigma_total": (prob["sigma_total"], 2),
        "sg_lo": (min(sens), 1),
        "sg_hi": (max(sens), 1),
        "ps_lo": (sens[max(sens)] * 100, 0),
        "ps_hi": (sens[min(sens)] * 100, 0),
        "n_half": (acc["flavio_abaixo_mais_de_meio_ponto"], 0),
        "tiny": (abs(tiny[0]["erro_flavio"]), 2),
        "valid_err": (prob["erro_agregado_1T_2026_flavio_valido"], 2),
        "n_neg2": (sum(e < 0 for e in f["runoff_error"]), 0),
        "n_casa": (len(casa), 0),
        "n_matched": (rank["validacao_pindograma"]["institutos_casados"], 0),
        "n_conf_ok": (len(conf) - len(differ), 0),
        "n_conf_diff": (len(differ), 0),
        "n_diff_agg": (sum(c["registro"] in in_aggregate for c in differ), 0),
        "bip": (acc["erro_bipartidario_medio_finais"], 2),
        "lsub": (sub, 0),
        "lover": (over, 0),
        "lhit": (hit, 0),
        "corr12": (prob["corr_erro_1T_x_2T_mesmo_ano"], 2),
        "v_pro": (v["anos_pro_PT"], 0),
        "v_n": (v["anos_total"], 0),
        "p_pro": (p["anos_pro_PT"], 0),
        "p_n": (p["anos_total"], 0),
    }
    for year, e1, e2 in zip(f["years"], f["first_round_error"], f["runoff_error"], strict=True):
        out[f"e1_{year}"] = (e1, 2)
        out[f"e2_{year}"] = (e2, 2)
    return out


def rendered(lang: str) -> dict[str, str]:
    """Format every value of ``readme_values()`` with the separators of ``lang``."""
    return {k: str(v) if k == "tests" else mb.fmt(v, lang, d) for k, (v, d) in readme_values().items()}


def aria_label(kind: str, lang: str) -> str:
    """Return the accessible label (already escaped) of one light-theme picture."""
    svg = (BRAND / f"{kind}-{lang}-light.svg").read_text(encoding="utf-8")
    return re.search(r'aria-label="([^"]*)"', svg).group(1)


def _normaliza(tok: str) -> str:
    """One form for a number: no thousands separator, dot decimal, hyphen as the sign."""
    t = tok.replace("−", "-")
    if re.fullmatch(r"[-+]?\d{1,3}(?:[.,]\d{3})+", t):
        return re.sub(r"[.,]", "", t)
    return t.replace(",", ".")


def _perfil(texto: str) -> tuple[Counter, Counter, Counter]:
    """Numbers, link targets and structure of a README, comparable across languages."""
    texto = texto.replace("\u200e", "")
    sem_link = ALVO.sub(" ", texto)
    sem_link = re.sub(r"https?://\S+", " ", sem_link)
    sem_link = re.sub(r"`[^`]*`", " ", sem_link)
    nums = Counter(_normaliza(t) for t in NUM.findall(sem_link))
    alvos = Counter(
        a or b
        for a, b in ALVO.findall(texto)
        if not re.fullmatch(r"README(\.[\w-]+)?\.md", a or b)
        and "img.shields.io" not in (a or b)
        and not re.search(r"assets/brand/(banner|cards|chart)-", a or b)
    )
    linhas = texto.split("\n")
    estrutura = Counter(
        {
            "sections": sum(ln.startswith("## ") for ln in linhas),
            "table rows": sum(ln.startswith("|") for ln in linhas),
            "pictures": texto.count("<picture>"),
            "code blocks": texto.count("```") // 2,
            "callouts": sum(ln.startswith("> [!") for ln in linhas),
        }
    )
    return nums, alvos, estrutura


def setUpModule() -> None:
    """Silence the sealed scripts' unclosed-file warnings (they are sealed, so they stay as they are)."""
    warnings.simplefilter("ignore", ResourceWarning)


class TestFatosDaArte(unittest.TestCase):
    """The pictures are generated from the result files, never typed."""

    def test_facts_json_e_o_que_o_gerador_mede_hoje(self) -> None:
        gravado = json.loads((BRAND / "facts.json").read_text(encoding="utf-8"))
        self.assertEqual(gravado, json.loads(json.dumps(mb.measure())))

    def test_manchetes_sao_as_publicadas(self) -> None:
        f = mb.measure()
        self.assertEqual((f["n_rounds"], f["n_pollsters"]), (38, 17))
        self.assertAlmostEqual(f["median"], 51.0, places=2)
        self.assertAlmostEqual(f["p_central"], 0.77, places=2)
        self.assertAlmostEqual(f["p_min"], 0.55, places=2)
        self.assertAlmostEqual(f["p_max"], 0.79, places=2)
        self.assertAlmostEqual(f["rms_runoff"], 1.25, places=2)
        self.assertEqual(f["years"], [2002, 2006, 2010, 2014, 2018, 2022])
        self.assertEqual(f["first_round_underestimated"], 6)
        self.assertTrue(all(e < 0 for e in f["first_round_error"]))
        self.assertEqual((f["comparable_polls"], f["comparable_polls_below_result"]), (11, 11))

    def test_toda_figura_existe_nos_cinco_idiomas_e_dois_temas(self) -> None:
        for lang in LANGS:
            for tema in THEMES:
                for tipo in ("banner", "cards", "chart"):
                    arq = BRAND / f"{tipo}-{lang}-{tema}.svg"
                    self.assertTrue(arq.is_file(), arq.name)
                    self.assertIn("<title>", arq.read_text(encoding="utf-8"))
        for marca in ("lab-lockup-light.png", "lab-lockup-dark.png"):
            self.assertTrue((BRAND / marca).is_file(), marca)

    def test_figuras_sao_as_que_o_gerador_escreveria(self) -> None:
        f = mb.measure()
        for lang in LANGS:
            for tema in THEMES:
                for tipo, fn in (("banner", mb.banner), ("cards", mb.cards), ("chart", mb.chart)):
                    self.assertEqual(
                        (BRAND / f"{tipo}-{lang}-{tema}.svg").read_text(encoding="utf-8"),
                        fn(mb.SPEC, lang, tema, f),
                        f"{tipo} {lang} {tema}",
                    )


class TestReadmes(unittest.TestCase):
    """The five README files print the same published numbers."""

    def test_numeros_do_dado_em_cada_idioma(self) -> None:
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            self.assertNotIn("{{", texto, nome)
            for chave, valor in rendered(lang).items():
                self.assertIn(valor, texto, f"{nome} lacks {chave} = {valor}")

    def test_alt_das_figuras_e_o_rotulo_do_svg(self) -> None:
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for tipo in ("banner", "cards", "chart"):
                self.assertIn(f'alt="{aria_label(tipo, lang)}"', texto, f"{nome} {tipo}")

    def test_contagem_de_testes_selados(self) -> None:
        n = rendered("en")["tests"]
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            self.assertIn(f"-{n}_passing-", texto, nome)
            self.assertRegex(texto, rf"\| [^|]+ \| {n} [^|]*`tests/`", nome)
        ultimo = sorted((RAIZ / "tests").glob("test_*.py"))[-1]
        funcoes = re.findall(r"^def (test_\w+)", ultimo.read_text(encoding="utf-8"), re.M)
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            esperado = "".join(f"[ok] {ultimo.name}::{f}\n" for f in funcoes[-3:]) + "provenance verified: "
            self.assertIn(esperado, texto, nome)

    def test_retrato_datado_e_veredito(self) -> None:
        """The runoff is a snapshot of 23 October 2026; the verdict exists and every README points to it."""
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            self.assertIn("2026-10-23", texto, nome)
            self.assertIn("PREREGISTRATION.md", texto, nome)
            self.assertEqual(texto.count("> [!WARNING]"), 1, nome)
        veredito = (RAIZ / "PREREGISTRATION.md").read_text(encoding="utf-8").split("## Veredito")[1]
        self.assertEqual([f"| P{i} |" in veredito for i in range(1, 8)], [True] * 7)

    def test_seletor_de_idiomas_e_destaque_do_corrente(self) -> None:
        for lang, nome in LANGS.items():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            topo = texto.split("![")[0]  # the selector comes before the first badge
            for outro, arq in LANGS.items():
                if outro == lang:
                    self.assertNotIn(f"]({arq})", topo, nome)
                else:
                    self.assertIn(f"]({arq})", topo, nome)

    def test_paridade_com_o_ingles(self) -> None:
        n_en, a_en, e_en = _perfil((RAIZ / LANGS["en"]).read_text(encoding="utf-8"))
        for lang, nome in LANGS.items():
            if lang == "en":
                continue
            n, a, e = _perfil((RAIZ / nome).read_text(encoding="utf-8"))
            self.assertEqual(dict(n_en - n), {}, f"{nome}: numbers missing")
            self.assertEqual(dict(n - n_en), {}, f"{nome}: numbers added")
            # The project page is the same page in another language.
            for alvos in (a_en, a):
                for alvo in [x for x in alvos if "/repositorios/" in x]:
                    alvos["project page"] += alvos.pop(alvo)
            self.assertEqual(dict(a_en - a), {}, f"{nome}: link targets missing")
            self.assertEqual(dict(a - a_en), {}, f"{nome}: link targets added")
            self.assertEqual(dict(e_en), dict(e), f"{nome}: structure differs")

    def test_todo_arquivo_local_citado_existe(self) -> None:
        """Every local image, link or recording a README names exists in the tree."""
        for nome in LANGS.values():
            texto = (RAIZ / nome).read_text(encoding="utf-8")
            for a, b in ALVO.findall(texto):
                alvo = (a or b).split("#")[0]
                if not alvo or re.match(r"[a-z]+:", alvo):
                    continue
                self.assertTrue((RAIZ / alvo).exists(), f"{nome} names {alvo}, which does not exist")


if __name__ == "__main__":
    unittest.main()
