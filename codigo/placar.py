"""Placar das previsões P1 a P7 (PREREGISTRATION.md) contra a totalização oficial do 2º turno de 2026.

Entradas: resultados/{modelo_2t,probabilidade,acuracia_1t_2026}.json, com as pesquisas congeladas em 23/10/2026, e
dados/resultado_2t_2026.json, os campos usados do arquivo de totalização do TSE, com o endereço e o SHA-256 do original.
Saída: resultados/placar.json. Pesquisa divulgada depois de 23/10 não entra, como o registro manda.

Uso: python3 -I codigo/placar.py
"""
import json
import math
import statistics as st
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "codigo"))

import probabilidade as P  # noqa: E402
import ranking as R  # noqa: E402

RESULTADOS = RAIZ / "resultados"
OFICIAL = RAIZ / "dados/resultado_2t_2026.json"
# Valores escritos em PREREGISTRATION.md; não são recalculados aqui.
P2_IC80, P2_IC95, P3_LIMITE, P5_FAIXA, P6_LIMITE = (49.2, 52.8), (47.9, 54.1), 1.25, (-0.2, 0.4), 1.9


def le(nome):
    return json.loads((RESULTADOS / nome).read_text(encoding="utf-8"))


def resultado_oficial():
    """Votos do arquivo do TSE; falha se a totalização não estiver completa ou não fechar."""
    d = json.loads(OFICIAL.read_text(encoding="utf-8"))
    fl, lu, validos = d["votos_flavio"], d["votos_lula"], d["votos_validos"]
    assert d["turno"] == "2" and d["totalizacao_final"] and d["secoes_totalizadas_pct"] == "100,00" and fl + lu == validos
    return {"gerado_pelo_tse": d["gerado_pelo_tse"], "votos_flavio": fl, "votos_lula": lu, "votos_validos": validos,
            "flavio_valido": 100 * fl / validos, "lula_valido": 100 * lu / validos}


def spearman_empates(a, b):
    """Spearman com posto médio nos empates (ranking.spearman desempata pela ordem da lista)."""
    def postos(v):
        return [sum(x < y for x in v) + (sum(x == y for x in v) + 1) / 2 for y in v]
    return st.correlation(postos(a), postos(b))


def chance_ate(real, mu, sigma, gl, sims=200_000, seed=3):
    """Chance que o modelo central dava a um resultado igual ou menor que o real (mesma t e mesma escala de P1)."""
    import random
    rnd = random.Random(seed)
    return sum(mu + sigma * rnd.gauss(0, 1) / math.sqrt(rnd.gammavariate(gl / 2, 2) / gl) <= real for _ in range(sims)) / sims


def main():
    m2, pr, a1 = le("modelo_2t.json"), le("probabilidade.json"), le("acuracia_1t_2026.json")
    of = resultado_oficial()
    real = of["flavio_valido"]
    # P1 foi escrita como 0,77; os escores do registro (0,052 e 0,595) usam a probabilidade sem arredondar.
    p1 = next(c["P_t"] for c in pr["cenarios"] if c["centro"].startswith("CENTRAL") and c["ajuste_vies"] == 0)
    ult = {r["inst"]: r["v"] for r in m2["ultima_rodada"]}
    erro = {i: v - real for i, v in ult.items()}
    mediana = st.median(ult.values())
    erro_mediana = mediana - real
    longo = st.median(v for i, v in ult.items() if i in P.HISTORICO_LONGO) - real
    demais = st.median(v for i, v in ult.items() if i not in P.HISTORICO_LONGO) - real

    def no_2t(nome):
        return next(i for i in ult if nome in (i, *i.split("/")))
    pares = [(no_2t(r["instituto"]), r["m5"]) for r in a1["ultima_por_instituto"]]
    m5_1t, m5_2t = [m for _, m in pares], [2 * erro[i] for i, _ in pares]  # na disputa a dois, M5 = 2 x erro na fatia
    rho = spearman_empates(m5_1t, m5_2t)
    # A Palver publicou percentuais sobre o total de votos, não sobre os válidos: a conta sem ela.
    sem = [r for r in a1["ultima_por_instituto"] if r["instituto"] != "Palver"]
    sem_palver = {"n": len(sem), "flavio_abaixo": sum(r["erro_flavio"] < 0 for r in sem),
                  "flavio_abaixo_mais_de_meio_ponto": sum(r["erro_flavio"] < -0.5 for r in sem),
                  "lula_sub_sobre_acerto": [sum(r["erro_lula"] < -0.5 for r in sem), sum(r["erro_lula"] > 0.5 for r in sem),
                                            sum(abs(r["erro_lula"]) <= 0.5 for r in sem)],
                  "erro_flavio_medio": st.mean(r["erro_flavio"] for r in sem),
                  "erro_bipartidario_medio": st.mean(r["erro_bipartidario_flavio"] for r in sem),
                  "spearman_P5": spearman_empates([r["m5"] for r in sem], [2 * erro[no_2t(r["instituto"])] for r in sem])}
    ate7 = [r["v"] for r in m2["ultima_rodada"] if r["dias"] <= 7]
    erro_media_7d = st.mean(ate7) - real
    serie = [v["erro"] for a, v in pr["erro_agregado_2T_por_ano"].items() if int(a) >= 2002]

    res = {
        "oficial": of,
        "P1": {"probabilidade": p1, "ocorreu": real > 50, "brier": (p1 - (real > 50)) ** 2, "brier_moeda": 0.25},
        "P2": {"dentro_80": P2_IC80[0] <= real <= P2_IC80[1], "dentro_95": P2_IC95[0] <= real <= P2_IC95[1],
               "chance_de_resultado_ate_o_real": chance_ate(real, pr["centro_ref"], pr["sigma_total"], pr["gl_t"])},
        "P3": {"mediana": mediana, "erro": erro_mediana, "acertou": abs(erro_mediana) < P3_LIMITE},
        "P4": {"erro_historico_longo": longo, "erro_demais": demais, "acertou": abs(longo) < abs(demais)},
        "P5": {"n": len(pares), "spearman": rho, "spearman_desempate_pela_ordem": R.spearman(m5_1t, m5_2t),
               "spearman_so_pelo_tamanho_do_erro": spearman_empates(list(map(abs, m5_1t)), list(map(abs, m5_2t))),
               "acertou": P5_FAIXA[0] <= rho <= P5_FAIXA[1]},
        "P6": {"erro": erro_mediana, "acertou": abs(erro_mediana) < P6_LIMITE},
        "P7": {"erro_gerp": erro["Gerp"], "erro_vox_brasil": erro["Vox Brasil"], "erro_mediana": erro_mediana,
               "acertou": min(abs(erro["Gerp"]), abs(erro["Vox Brasil"])) > abs(erro_mediana)},
        "primeiro_turno_sem_palver": sem_palver,
        "erro_por_instituto": dict(sorted(erro.items(), key=lambda x: abs(x[1]))),
        "institutos_acima_do_resultado": sum(e > 0 for e in erro.values()),
        "serie_historica": {"erro_2026_ate_7_dias": erro_media_7d, "k": len(ate7), "maior_desde_2002": abs(erro_media_7d) > max(map(abs, serie)),
                            "rms_2002_2022": math.sqrt(st.mean(e * e for e in serie)),
                            "rms_2002_2026": math.sqrt(st.mean(e * e for e in [*serie, erro_media_7d]))},
    }
    (RESULTADOS / "placar.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps(res, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
