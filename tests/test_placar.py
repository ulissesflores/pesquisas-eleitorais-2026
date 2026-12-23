"""Trava os números do veredito de PREREGISTRATION.md contra o arquivo oficial do TSE e as rodadas de 23/10/2026."""
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PLACAR = json.loads((RAIZ / "resultados/placar.json").read_text(encoding="utf-8"))
REGISTRO = (RAIZ / "PREREGISTRATION.md").read_text(encoding="utf-8")


def br(x, casas=2):
    return f"{x:.{casas}f}".replace(".", ",")


def test_resultado_oficial():
    of = PLACAR["oficial"]
    assert (of["votos_lula"], of["votos_flavio"]) == (64_256_232, 59_826_041)
    assert (br(of["lula_valido"]), br(of["flavio_valido"])) == ("51,79", "48,21")


def test_previsoes_como_registradas():
    """As sete linhas de 23/10/2026 continuam palavra por palavra."""
    tabela = REGISTRO.split("## Emendas")[0]
    for linha in ("| P1 | Flávio vence com probabilidade 0,77 |", "entre 49,2% e 52,8% (80%) e entre 47,9% e 54,1% (95%)",
                  "será menor que 1,25 pp", "(50,66) erra menos que a dos demais (51,02)", "entre -0,2 e 0,4",
                  "menor que 1,9 pp em módulo", "ficam ambos mais longe do resultado que a mediana"):
        assert linha in tabela, linha


def test_veredito_bate_com_a_conta():
    v = REGISTRO.split("## Veredito")[1]
    p = PLACAR
    assert [p["P1"]["ocorreu"], p["P2"]["dentro_80"], p["P2"]["dentro_95"]] == [False, False, True]
    assert [p[k]["acertou"] for k in ("P3", "P4", "P5", "P6", "P7")] == [False, True, False, False, False]
    for n in (br(p["P1"]["brier"], 3), br(p["P3"]["erro"]), br(p["P4"]["erro_historico_longo"]), br(p["P4"]["erro_demais"]),
              br(p["P5"]["spearman"]), br(p["P7"]["erro_gerp"]), br(p["P7"]["erro_vox_brasil"]),
              br(100 * p["P2"]["chance_de_resultado_ate_o_real"], 1) + "%", br(p["serie_historica"]["rms_2002_2026"])):
        assert n in v, n
    assert p["institutos_acima_do_resultado"] == len(p["erro_por_instituto"]) == 17
    assert p["serie_historica"]["maior_desde_2002"] and p["serie_historica"]["k"] == 15


def test_conta_sem_a_palver():
    """Os números sem a Palver estão nos README, e tirá-la não muda o veredito das previsões 5 e 6."""
    s = PLACAR["primeiro_turno_sem_palver"]
    assert (s["n"], s["flavio_abaixo"], s["flavio_abaixo_mais_de_meio_ponto"]) == (11, 11, 10)
    assert s["lula_sub_sobre_acerto"] == [4, 4, 3]
    # Com sinal, como no registro, ou só pelo tamanho do erro: fora da faixa de -0,2 a 0,4.
    assert PLACAR["P5"]["spearman_so_pelo_tamanho_do_erro"] < -0.2
    assert s["spearman_P5"] > 0.4 and abs(PLACAR["P6"]["erro"]) > abs(s["erro_bipartidario_medio"])
    texto = (RAIZ / "README.pt-BR.md").read_text(encoding="utf-8")
    for n in (br(s["erro_bipartidario_medio"]), br(s["erro_flavio_medio"])):
        assert n.replace("-", "−") in texto, n
