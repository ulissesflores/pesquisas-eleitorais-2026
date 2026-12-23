# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Draw the README banner, finding cards and a bar chart from a spec, in five languages.

Purpose
-------
Draws every picture of the README from the repository's own results (``resultados/*.json``); no
number is typed by hand. Claim map ("no picture without a claim"): the banner and card 1, the
runoff median of 23 October 2026 (the last poll of each pollster) beside the official result; card 2,
the central win probability beside the outcome; card 3 and the first-round
rows of the chart, the error of the final poll average against the right-wing candidate in the six
elections from 2002 to 2022; card 4 and the runoff rows of the chart, the size and the lack of
direction of the same error in the six presidential runoffs. The official
result of the 2026 runoff is read from ``resultados/placar.json``.

Inputs
------
``SPEC``: per-language texts, a ``facts()`` callable, four cards, one chart.

Outputs
-------
``banner-<lang>-<theme>.svg``, ``cards-<lang>-<theme>.svg``, ``chart-<lang>-<theme>.svg`` for the
languages en, pt-BR, es, it, he and the themes light, dark.

How to run
----------
``python3 assets/brand/make_brand.py`` from the repository root (standard library only).

Status
------
Presentation of results already registered; nothing here is an analysis.

Author
------
Carlos Ulisses Flores, ORCID 0000-0002-6034-7765. https://github.com/ulissesflores/pesquisas-eleitorais-2026
"""

# ruff: noqa: E501

from __future__ import annotations

from html import escape
from pathlib import Path

FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
LANGS = ("en", "pt-BR", "es", "it", "he")
MARKS = {
    "en": dict(rtl=False, thousands=",", decimal="."),
    "pt-BR": dict(rtl=False, thousands=".", decimal=","),
    "es": dict(rtl=False, thousands=".", decimal=","),
    "it": dict(rtl=False, thousands=".", decimal=","),
    "he": dict(rtl=True, thousands=",", decimal="."),
}
THEMES = {
    "dark": dict(
        bg="#0f1115",
        panel="#171a21",
        line="#343b47",
        ink="#e6e8ec",
        mute="#a3acb9",
        acc="#fb923c",
        on_acc="#2a1203",
        neg="#60a5fa",
        flat="#7b8696",
    ),
    "light": dict(
        bg="#ffffff",
        panel="#f3f5f8",
        line="#c6ccd6",
        ink="#1b1f27",
        mute="#4d5766",
        acc="#c2410c",
        on_acc="#ffffff",
        neg="#1d4ed8",
        flat="#8b95a5",
    ),
}


def fmt(value: float, lang: str, decimals: int = 0, sign: bool = False) -> str:
    """Format a number with the separators of the language (true minus sign, LRM in Hebrew)."""
    t = MARKS[lang]
    s = f"{abs(value):,.{decimals}f}".replace(",", "\0").replace(".", t["decimal"]).replace("\0", t["thousands"])
    mark = "\u200e" if t["rtl"] else ""
    if value < 0:
        return mark + "\u2212" + s
    return mark + (("+" + s) if sign and value > 0 else s)


def wrap(s: str, width: int) -> list[str]:
    """Split text into lines of at most ``width`` characters, breaking only between words."""
    lines, cur = [], ""
    for w in s.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur)
            cur = w
        else:
            cur = f"{cur} {w}".strip()
    return lines + [cur]


def text(x, y, s, fill, size, weight=400, anchor="start", rtl=False, mono=False) -> str:
    """Return an SVG text element; ``anchor`` is visual (``start`` = left edge, also in RTL)."""
    d = ' direction="rtl" unicode-bidi="plaintext"' if rtl else ""
    if rtl:
        # "plaintext" takes the direction from the first letter: the mark keeps a line that starts
        # with a Latin word running from right to left.
        s = "\u200f" + s
    if rtl and anchor in ("start", "end"):
        anchor = "end" if anchor == "start" else "start"
    fam = MONO if mono else FONT
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}"{d} font-family="{fam}" font-size="{size}" '
        f'font-weight="{weight}" fill="{fill}">{escape(s)}</text>'
    )


def svg(w: int, h: int, alt: str, body: list[str]) -> str:
    """Wrap drawing elements in an accessible SVG document."""
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
        f'role="img" aria-label="{escape(alt)}"><title>{escape(alt)}</title>{"".join(body)}</svg>\n'
    )


def mark_bars(x: int, y: int, c: dict) -> str:
    """Default mark: a panel with three horizontal bars, the first one in the accent colour."""
    g = [f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" stroke="{c["line"]}" stroke-width="2"/>']
    for i in range(3):
        ry = y + 26 + i * 38
        fill = c["acc"] if i == 0 else c["flat"]
        g.append(f'<rect x="{x + 26}" y="{ry}" width="98" height="28" rx="7" fill="{fill}"/>')
        g.append(
            f'<rect x="{x + 40}" y="{ry + 11}" width="{54 if i == 0 else 38}" height="6" rx="3" '
            f'fill="{c["on_acc"] if i == 0 else c["bg"]}" opacity="0.85"/>'
        )
    return "".join(g)


def mark_wave(x: int, y: int, c: dict) -> str:
    """Mark for noise and signal: a flat line with one accent spike inside a panel."""
    g = [f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" stroke="{c["line"]}" stroke-width="2"/>']
    pts = [(24, 80), (44, 74), (58, 86), (72, 70), (82, 92), (94, 60), (104, 98), (114, 76), (126, 82)]
    path = " ".join(f"{'M' if i == 0 else 'L'}{x + px} {y + py}" for i, (px, py) in enumerate(pts))
    g.append(
        f'<path d="{path}" fill="none" stroke="{c["flat"]}" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    g.append(f'<circle cx="{x + 94}" cy="{y + 60}" r="9" fill="{c["acc"]}"/>')
    g.append(f'<line x1="{x + 24}" y1="{y + 118}" x2="{x + 126}" y2="{y + 118}" stroke="{c["line"]}" stroke-width="3"/>')
    return "".join(g)


def mark_gap(x: int, y: int, c: dict) -> str:
    """Mark for an estimate against a measurement: a tall outlined bar beside a short accent bar."""
    g = [f'<rect x="{x}" y="{y}" width="150" height="150" rx="26" fill="{c["panel"]}" stroke="{c["line"]}" stroke-width="2"/>']
    g.append(
        f'<rect x="{x + 28}" y="{y + 26}" width="38" height="98" rx="8" fill="none" '
        f'stroke="{c["flat"]}" stroke-width="5" stroke-dasharray="9 7"/>'
    )
    g.append(f'<rect x="{x + 84}" y="{y + 100}" width="38" height="24" rx="8" fill="{c["acc"]}"/>')
    g.append(f'<line x1="{x + 24}" y1="{y + 126}" x2="{x + 126}" y2="{y + 126}" stroke="{c["line"]}" stroke-width="3"/>')
    return "".join(g)


MARK_FUNCS = {"bars": mark_bars, "wave": mark_wave, "gap": mark_gap}


def banner(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the README banner for one language and theme (``{name}`` fields of the tag are filled from ``spec["vars"]``)."""
    c, T = THEMES[theme], spec["text"][lang]
    tag = T["tag"].format(**spec["vars"](facts, lang)) if "vars" in spec else T["tag"]
    rtl = MARKS[lang]["rtl"]
    w, h = 1280, 300
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    mark = MARK_FUNCS[spec.get("mark", "bars")]
    if rtl:
        body.append(mark(w - 70 - 150, 75, c))
        ax = w - 70 - 150 - 36
    else:
        body.append(mark(70, 75, c))
        ax = 70 + 150 + 36
    side = "end" if rtl else "start"
    body.append(text(ax, 110, spec["repo"], c["acc"], 20, 600, side, mono=True))
    body.append(text(ax, 168, T["title"], c["ink"], min(56, int(930 / (len(T["title"]) * 0.52))), 700, side, rtl))
    for k, line in enumerate(wrap(tag, 78 if not rtl else 66)):
        body.append(text(ax, 212 + k * 30, line, c["ink"], 22, 400, side, rtl))
    body.append(text(ax, 276, T["chips"], c["mute"], 16, 400, side, rtl))
    return svg(w, h, f"{spec['repo']}: {tag}", body)


def cards(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the four finding cards; ``spec["cards"]`` gives value callables and tones."""
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    shown = [card["value"](facts, lang) for card in spec["cards"]]
    w, h, cw, gap = 1280, 220, 292, 20
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    order = list(range(4))
    if rtl:
        order.reverse()
    for pos, i in enumerate(order):
        x = 30 + pos * (cw + gap)
        body.append(
            f'<rect x="{x}" y="24" width="{cw}" height="172" rx="14" fill="{c["panel"]}" '
            f'stroke="{c["line"]}" stroke-width="1.5"/>'
        )
        cx = x + cw - 24 if rtl else x + 24
        anchor = "end" if rtl else "start"
        fill = c.get(spec["cards"][i].get("tone", "ink"), c["ink"])
        size = 50 if len(shown[i]) <= 8 else 38
        body.append(text(cx, 90, shown[i], fill, size, 700, anchor))
        label = T["cards"][i].format(**spec["vars"](facts, lang)) if "vars" in spec else T["cards"][i]
        for k, line in enumerate(wrap(label, 30 if not rtl else 26)[:4]):
            body.append(text(cx, 124 + k * 21, line, c["ink"], 15, 400, anchor, rtl))
    v = spec["vars"](facts, lang) if "vars" in spec else {}
    alt = "; ".join(f"{n} {lbl.format(**v)}" for n, lbl in zip(shown, T["cards"], strict=True))
    return svg(w, h, alt, body)


def chart(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return a horizontal bar chart: one bar per row of ``spec["chart"]["rows"]``, common scale."""
    c, T = THEMES[theme], spec["text"][lang]
    ch = spec["chart"]
    rtl = MARKS[lang]["rtl"]
    rows = [(r["label"][lang], r["value"](facts), r.get("tone", "flat")) for r in ch["rows"]]
    dec = ch.get("decimals", 0)
    w = 1280
    top, rh = 96, 52
    h = top + rh * len(rows) + 70
    vmax = max(abs(v) for _, v, _ in rows)
    lab_w, val_w = 420, 150
    x0 = w - 40 - lab_w if rtl else 40 + lab_w
    span = w - 80 - lab_w - val_w
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(
        text(
            w - 40 if rtl else 40,
            52,
            T["chart_title"],
            c["ink"],
            min(26, int(1160 / (len(T["chart_title"]) * 0.56))),
            700,
            "end" if rtl else "start",
            rtl,
        )
    )
    for i, (label, v, tone) in enumerate(rows):
        y = top + i * rh
        n = max(2, round(span * abs(v) / vmax)) if vmax else 2
        bare = v == 0 and not ch.get("zero_stub", True)  # a zero draws no bar when the spec says so
        n = 0 if bare else n
        fill = c.get(tone, c["flat"])
        if rtl:
            bx = x0 - n
            if not bare:
                body.append(f'<rect x="{bx}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>')
            body.append(text(w - 40, y + 21, label, c["ink"], 18, 500, "end", True))
            body.append(text(bx - 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "end"))
        else:
            if not bare:
                body.append(f'<rect x="{x0}" y="{y}" width="{n}" height="30" rx="6" fill="{fill}"/>')
            body.append(text(40, y + 21, label, c["ink"], 18, 500, "start"))
            body.append(text(x0 + n + 14, y + 22, fmt(v, lang, dec), c["ink"], 19, 700, "start"))
    foot = ch.get("note", {}).get(lang, "")
    if foot:
        body.append(text(w - 40 if rtl else 40, h - 24, foot, c["mute"], 15, 400, "end" if rtl else "start", rtl))
    alt = f"{T['chart_title']}: " + "; ".join(f"{a} {fmt(v, lang, dec)}" for a, v, _ in rows)
    return svg(w, h, alt, body)


def write_all(spec: dict, out: Path, facts: dict) -> list[str]:
    """Write every SVG and return the file names."""
    names = []
    for lang in LANGS:
        for theme in THEMES:
            drawn = {
                "banner": banner(spec, lang, theme, facts),
                "cards": cards(spec, lang, theme, facts),
                "chart": chart(spec, lang, theme, facts),
            }
            for kind, source in drawn.items():
                name = f"{kind}-{lang}-{theme}.svg"
                (out / name).write_text(source, encoding="utf-8")
                names.append(name)
    return names


# --------------------------------------------------------------------------------------------
# Repository-specific part: where each number comes from, and the five-language texts.
# --------------------------------------------------------------------------------------------

import importlib.util  # noqa: E402
import json  # noqa: E402
import statistics  # noqa: E402
import sys  # noqa: E402
import warnings  # noqa: E402

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent
LOCKUP = "lab-lockup-light.png"


def _round(x):
    """Round every float (recursively) to six places, the form the seal uses, so the facts hold on any platform."""
    if isinstance(x, float):
        return round(x, 6) + 0.0
    if isinstance(x, list):
        return [_round(v) for v in x]
    if isinstance(x, dict):
        return {k: _round(v) for k, v in x.items()}
    return x


def measure() -> dict:
    """Read every number the pictures show from ``resultados/*.json``.

    Returns
    -------
    dict
        The runoff median (last poll of each pollster, and over all rounds) and the central probability of 23 October 2026, the range of the
        probability over the scenarios without bias adjustment, the historical error of the
        poll average by election (first round and runoff, 2002 to 2022), its RMS in the runoffs,
        the count of comparable final first-round polls of 2026 below the result, and the official runoff result. Also
        written to ``facts.json`` and locked by ``test_brand_numbers.py``.
    """
    res = ROOT / "resultados"
    m = json.loads((res / "modelo_2t.json").read_text(encoding="utf-8"))
    p = json.loads((res / "probabilidade.json").read_text(encoding="utf-8"))
    a = json.loads((res / "acuracia_1t_2026.json").read_text(encoding="utf-8"))
    score = json.loads((res / "placar.json").read_text(encoding="utf-8"))
    first = {int(y): v["erro"] for y, v in p["erro_agregado_1T_por_ano"].items() if v["k"] >= 2}
    runoff = {int(y): v["erro"] for y, v in p["erro_agregado_2T_por_ano"].items() if v["k"] >= 2}
    assert sorted(first) == sorted(runoff), "first round and runoff cover the same elections"
    unbiased = [c["P_t"] for c in p["cenarios"] if c["rotulo_vies"] == "sem viés"]
    central = next(c["P_t"] for c in p["cenarios"] if c["centro"].startswith("CENTRAL:") and c["rotulo_vies"] == "sem viés")
    years = sorted(first)
    spec = importlib.util.spec_from_file_location("modelo_2t", ROOT / "codigo" / "modelo_2t.py")
    modelo = importlib.util.module_from_spec(spec)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", ResourceWarning)  # the sealed script leaves its CSV handle to the GC
        spec.loader.exec_module(modelo)  # only defines functions; the run is under ``__main__``
    every_round = [r["v"] for r in modelo.carrega()]
    assert len(every_round) == m["n_rodadas"]
    return _round(
        {
            "median": m["mediana"],
            "median_all_rounds": statistics.median(every_round),
            "n_rounds": m["n_rodadas"],
            "n_pollsters": m["n_institutos"],
            "p_central": central,
            "p_min": min(unbiased),
            "p_max": max(unbiased),
            "years": years,
            "first_round_error": [first[y] for y in years],
            "runoff_error": [runoff[y] for y in years],
            "first_round_underestimated": sum(first[y] < 0 for y in years),
            "rms_runoff": p["sigma_rms_2T"],
            "runoff_bias": p["vies_medio_2T_direita"],
            "runoff_bias_se": p["ep_vies"],
            "final_polls_2026": a["n_finais"],
            "comparable_polls": score["primeiro_turno_sem_palver"]["n"],
            "comparable_polls_below_result": score["primeiro_turno_sem_palver"]["flavio_abaixo"],
            "official_flavio": score["oficial"]["flavio_valido"],
            "official_lula": score["oficial"]["lula_valido"],
            "median_error": score["P3"]["erro"],
        }
    )


def _vars(f: dict, lang: str) -> dict:
    """Fill the ``{name}`` fields of the banner tag and the card labels."""
    return {
        "median": fmt(f["median"], lang, 1),
        "p": fmt(f["p_central"] * 100, lang, 0),
        "pmin": fmt(f["p_min"] * 100, lang, 0),
        "pmax": fmt(f["p_max"] * 100, lang, 0),
        "n": len(f["years"]),
        "npoll": f["n_pollsters"],
        "flavio": fmt(f["official_flavio"], lang, 2),
        "lula": fmt(f["official_lula"], lang, 2),
    }


def _row(en, pt, es, it, he):
    """Return one label in the five languages."""
    return {"en": en, "pt-BR": pt, "es": es, "it": it, "he": he}


SPEC = {
    "repo": "pesquisas-eleitorais-2026",
    "mark": "gap",
    "vars": _vars,
    "text": {
        "en": dict(
            title="Election polls 2026: who is right, who is wrong, and which way",
            tag="Median on 23 Oct 2026: {median}% for Flávio. Lula won with {lula}%. The poll average underestimated the right in {n} of {n} first rounds, 2002 to 2022.",
            chips="open data with source links  ·  standard library only  ·  sealed SHA-256 chain",
            cards=[
                "Flávio in the runoff, median of {npoll} pollsters on 23 Oct 2026; he got {flavio}%",
                "chance the model gave Flávio on 23 Oct 2026; Lula won",
                "first rounds, 2002 to 2022, in which the poll average underestimated the right",
                "typical error (RMS) of the poll average in the runoffs, 2002 to 2022",
            ],
            chart_title="Error of the final poll average for the right-wing candidate, by election (percentage points)",
            note="Polls up to 7 days before the vote, minus the official result, in valid votes. Negative = underestimated.",
            groups=("First round", "Runoff"),
        ),
        "pt-BR": dict(
            title="Pesquisas eleitorais 2026: quem acerta, quem erra e para que lado",
            tag="Mediana de 23 out 2026: {median}% para Flávio. Lula venceu com {lula}%. A média das pesquisas subestimou a direita em {n} de {n} primeiros turnos, 2002 a 2022.",
            chips="dados abertos com links de fonte  ·  só biblioteca padrão  ·  cadeia SHA-256 selada",
            cards=[
                "Flávio no segundo turno, mediana de {npoll} institutos em 23 out 2026; teve {flavio}%",
                "chance que o modelo deu a Flávio em 23 out 2026; Lula venceu",
                "primeiros turnos, 2002 a 2022, em que a média das pesquisas subestimou a direita",
                "erro típico (RMS) da média das pesquisas nos segundos turnos, 2002 a 2022",
            ],
            chart_title="Erro da média das pesquisas finais para o candidato de direita, por eleição (pontos percentuais)",
            note="Pesquisas até 7 dias antes do voto, menos o resultado oficial, em votos válidos. Negativo = subestimou.",
            groups=("Primeiro turno", "Segundo turno"),
        ),
        "es": dict(
            title="Encuestas electorales 2026: quién acierta, quién falla y hacia qué lado",
            tag="Mediana del 23 oct 2026: {median}% para Flávio. Lula ganó con {lula}%. El promedio de encuestas subestimó a la derecha en {n} de {n} primeras vueltas, 2002 a 2022.",
            chips="datos abiertos con enlaces de fuente  ·  solo biblioteca estándar  ·  cadena SHA-256 sellada",
            cards=[
                "Flávio en segunda vuelta, mediana de {npoll} institutos el 23 oct 2026; obtuvo {flavio}%",
                "probabilidad que el modelo dio a Flávio el 23 oct 2026; Lula ganó",
                "primeras vueltas, 2002 a 2022, en que el promedio subestimó a la derecha",
                "error típico (RMS) del promedio en las segundas vueltas, 2002 a 2022",
            ],
            chart_title="Error del promedio de las encuestas finales para el candidato de derecha, por elección (puntos porcentuales)",
            note="Encuestas hasta 7 días antes del voto, menos el resultado oficial, en votos válidos. Negativo = subestimó.",
            groups=("Primera vuelta", "Segunda vuelta"),
        ),
        "it": dict(
            title="Sondaggi elettorali 2026: chi ci azzecca, chi sbaglia e da che parte",
            tag="Mediana del 23 ott 2026: {median}% per Flávio. Lula ha vinto con {lula}%. La media dei sondaggi ha sottostimato la destra in {n} primi turni su {n}, 2002-2022.",
            chips="dati aperti con link alle fonti  ·  solo libreria standard  ·  catena SHA-256 sigillata",
            cards=[
                "Flávio al ballottaggio, mediana di {npoll} istituti il 23 ott 2026; ha avuto {flavio}%",
                "probabilità data dal modello a Flávio il 23 ott 2026; ha vinto Lula",
                "primi turni, 2002-2022, in cui la media dei sondaggi ha sottostimato la destra",
                "errore tipico (RMS) della media dei sondaggi nei ballottaggi, 2002-2022",
            ],
            chart_title="Errore della media dei sondaggi finali per il candidato di destra, per elezione (punti percentuali)",
            note="Sondaggi fino a 7 giorni prima del voto, meno il risultato ufficiale, in voti validi. Negativo = sottostimato.",
            groups=("Primo turno", "Ballottaggio"),
        ),
        "he": dict(
            title="סקרי בחירות 2026: מי צודק, מי טועה ולאיזה כיוון",
            tag="חציון 23 באוק׳ 2026: {median}% ל-Flávio. Lula ניצח עם {lula}%. ממוצע הסקרים המעיט בימין ב-{n} מתוך {n} סיבובים ראשונים, 2002 עד 2022.",
            chips="נתונים פתוחים עם קישורי מקור  ·  ספרייה סטנדרטית בלבד  ·  שרשרת SHA-256 חתומה",
            cards=[
                "Flávio בסיבוב השני, חציון {npoll} מכונים ב-23 באוק׳ 2026; קיבל {flavio}%",
                "הסיכוי שנתן המודל ל-Flávio ב-23 באוק׳ 2026; Lula ניצח",
                "סיבובים ראשונים, 2002 עד 2022, שבהם ממוצע הסקרים העריך בחסר את הימין",
                "שגיאה אופיינית (RMS) של ממוצע הסקרים בסיבובים השניים, 2002 עד 2022",
            ],
            chart_title="שגיאת ממוצע הסקרים האחרונים עבור מועמד הימין, לפי בחירות (נקודות אחוז)",
            note="סקרים עד 7 ימים לפני ההצבעה, פחות התוצאה הרשמית, בקולות כשרים. שלילי = הערכה בחסר.",
            groups=("סיבוב ראשון", "סיבוב שני"),
        ),
    },
    "cards": [
        {"value": lambda f, lang: fmt(f["median"], lang, 1) + "%", "tone": "acc"},
        {"value": lambda f, lang: fmt(f["p_central"] * 100, lang, 0) + "%", "tone": "acc"},
        {"value": lambda f, lang: f"{f['first_round_underestimated']}/{len(f['years'])}", "tone": "neg"},
        {"value": lambda f, lang: fmt(f["rms_runoff"], lang, 2) + " pp", "tone": "ink"},
    ],
}


def chart_diverging(spec: dict, lang: str, theme: str, facts: dict) -> str:
    """Return the diverging bar chart: the error by election, first round above and runoff below.

    Bars start at the zero line and run left (underestimated) or right (overestimated); the
    numeric axis keeps its direction in Hebrew, only the labels and titles are mirrored.
    """
    c, T = THEMES[theme], spec["text"][lang]
    rtl = MARKS[lang]["rtl"]
    w, rh, lab_w = 1280, 34, 130
    groups = [
        (T["groups"][0], facts["first_round_error"], "acc"),
        (T["groups"][1], facts["runoff_error"], "flat"),
    ]
    values = [v for _, vs, _ in groups for v in vs]
    lo, hi = -8.0, 2.0
    assert lo <= min(values) and max(values) <= hi
    px0, px1 = (40, w - 40 - lab_w) if rtl else (40 + lab_w, w - 40)
    unit = (px1 - px0) / (hi - lo)
    zero = px0 + (0 - lo) * unit
    top = 96
    h = top + 2 * (28 + len(facts["years"]) * rh + 22) + 40
    side = "end" if rtl else "start"
    lab_x = w - 40 if rtl else 40
    size = min(26, int(1160 / (len(T["chart_title"]) * 0.56)))
    body = [f'<rect width="{w}" height="{h}" rx="18" fill="{c["bg"]}"/>']
    body.append(text(lab_x, 52, T["chart_title"], c["ink"], size, 700, side, rtl))
    y = top
    alts = []
    for name, vs, tone in groups:
        body.append(text(lab_x, y + 6, name, c["mute"], 17, 700, side, rtl))
        y += 28
        for year, v in zip(facts["years"], vs, strict=True):
            n = max(2, round(abs(v) * unit))
            x = zero - n if v < 0 else zero
            body.append(f'<rect x="{x:.1f}" y="{y}" width="{n}" height="22" rx="5" fill="{c.get(tone, c["flat"])}"/>')
            body.append(text(lab_x, y + 17, str(year), c["ink"], 17, 500, side))
            tip = f"{x - 10:.1f}" if v < 0 else f"{x + n + 10:.1f}"
            body.append(text(tip, y + 18, fmt(v, lang, 2), c["ink"], 17, 700, "end" if v < 0 else "start"))
            alts.append(f"{name} {year} {fmt(v, lang, 2)}")
            y += rh
        y += 22
    body.append(f'<line x1="{zero:.1f}" y1="{top + 22}" x2="{zero:.1f}" y2="{y - 12}" stroke="{c["line"]}" stroke-width="2"/>')
    body.append(text(w - 40 if rtl else 40, h - 22, T["note"], c["mute"], 15, 400, side, rtl))
    return svg(w, h, f"{T['chart_title']}: " + "; ".join(alts), body)


chart = chart_diverging  # noqa: F811  (the shared writer draws this chart, not the plain bar chart)


def lab_mark_dark() -> None:
    """Derive ``lab-lockup-dark.png`` from the laboratory's original light lockup (needs Pillow)."""
    from PIL import Image

    light = Image.open(OUT / LOCKUP).convert("RGBA")
    r, g, b = (int(THEMES["dark"]["ink"][i : i + 2], 16) for i in (1, 3, 5))
    dark = Image.new("RGBA", light.size, (r, g, b, 0))
    dark.putalpha(light.getchannel("A"))
    dark.save(OUT / "lab-lockup-dark.png", optimize=True)


def main() -> None:
    """Write ``facts.json`` and every SVG next to this file; ``--lockup`` also derives the dark mark."""
    facts = measure()
    (OUT / "facts.json").write_text(json.dumps(facts, indent=2) + "\n", encoding="utf-8")
    names = write_all(SPEC, OUT, facts)
    if "--lockup" in sys.argv:
        lab_mark_dark()
    print(f"{len(names)} images + facts.json")


if __name__ == "__main__":
    main()
