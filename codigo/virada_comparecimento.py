# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Comparecimento contra ganho de margem, seção a seção, em 2022 e em 2026.

Pergunta: onde o comparecimento mais subiu entre os turnos, a diferença a favor de Lula também subiu mais? E isso é
próprio de 2026? A comparação com 2022 foi feita depois de ver o resultado de 2026.

O plano previa o teste em nível: comparecimento contra fatia do vencedor. Ele vem no fim de cada ano. O principal aqui é
uma variante, com a mudança entre os turnos no lugar do nível.

Unidade: seção com 50 eleitores aptos ou mais. Mudanças em pontos percentuais dos aptos do 2º turno. Inclinação por mínimos
quadrados sem peso: quanto a margem muda por ponto a mais de comparecimento. "Na zona" desconta a média de cada zona
eleitoral dentro de cada município; "zona só" junta os municípios de uma mesma zona. Cerca de uma seção em nove muda de
número de aptos entre os turnos; as linhas "sem mudança" usam só as que não mudaram.

Saída: tabelas na tela (resultados/virada_comparecimento.txt). Lê brutos/derivados/secoes_2026.parquet, de
virada_secoes.py, e secoes_2022.parquet, de virada_testes_secao.py.

Dependências fora da biblioteca padrão: requirements-virada.txt. Entradas: docs/virada.md.
Uso, a partir da raiz: python3 codigo/virada_comparecimento.py
Autor: Carlos Ulisses Flores, https://orcid.org/0000-0002-6034-7765
"""

import duckdb

CHAVE = ["uf", "mun", "z", "s"]
c = duckdb.connect()
c.execute("set memory_limit='4GB'; set threads=2")


def secoes(ano, direita, detalhe):
    """Votos dos dois turnos e aptos do 2º, uma linha por seção."""
    aptos = c.execute(f"""select SG_UF uf, CD_MUNICIPIO::int mun, NR_ZONA::int z, NR_SECAO::int s, max(QT_APTOS::int) filter (NR_TURNO='1') ap1,
        max(QT_APTOS::int) filter (NR_TURNO='2') ap
        from read_csv('brutos/tmp/{detalhe}',delim=';',quote='"',header=true,encoding='latin-1',all_varchar=true)
        where DS_CARGO='Presidente' group by all""").df()
    votos = c.execute(f"select * from 'brutos/derivados/secoes_{ano}.parquet'").df()
    d = votos.merge(aptos, on=CHAVE, validate="one_to_one")
    assert not d.isna().any().any()  # candidato sem voto na seção vale zero, não vazio
    d = d[d.ap >= 50].copy()
    d["x"] = 100 * (d.t2 - d.t1) / d.ap
    d["lula"] = 100 * (d.l2 - d.l1) / d.ap
    d["direita"] = 100 * (d[direita + "2"] - d[direita + "1"]) / d.ap
    d["margem"] = d.lula - d.direita
    d["nivel"] = 100 * d.t2 / d.ap
    d["fatia"] = 100 * d.l2 / (d.l2 + d[direita + "2"])
    return d


def inclinacao(d, y, x="x"):
    """Inclinação e correlação de y contra o comparecimento."""
    x, y = d[x] - d[x].mean(), d[y] - d[y].mean()
    return (x * y).sum() / (x * x).sum(), (x * y).sum() / ((x * x).sum() * (y * y).sum()) ** 0.5


for ano, direita, nome, detalhe in (
    (2022, "b", "Bolsonaro", "detalhe_votacao_secao_2022_BRASIL.csv"),
    (2026, "f", "Flávio", "detalhe_votacao_secao_2026_BR.csv"),
):
    d = secoes(ano, direita, detalhe)
    zona = d.groupby(["uf", "mun", "z"])
    dentro = d[["x", "lula", "direita", "margem"]] - zona[["x", "lula", "direita", "margem"]].transform("mean")
    print(f"--- {ano}: {len(d)} seções, {zona.ngroups} zonas")
    for rotulo, base in (("país", d), ("na zona", dentro)):
        for coluna, quem in (
            ("margem", "margem de Lula"),
            ("lula", "Lula"),
            ("direita", nome),
        ):
            b, r = inclinacao(base, coluna)
            print(f"{rotulo:8s} {quem:15s} inclinação={b:+.3f} correlação={r:+.3f}")
    d = d.sort_values(["x", *CHAVE], kind="stable").reset_index(drop=True)
    faixas = d.groupby(d.index * 10 // len(d) + 1)[["x", "margem"]].mean()
    print("décimo  comparecimento  margem de Lula")
    for i, f in faixas.iterrows():
        print(f"{i:6d}  {f.x:+14.2f}  {f.margem:+14.2f}")
    print("outros recortes da margem de Lula")
    fixas = d[d.ap == d.ap1]
    for rotulo, base, chave in (
        ("zona só", d, ["uf", "z"]),
        ("país, sem mudança", fixas, None),
        ("na zona, sem mudança", fixas, ["uf", "mun", "z"]),
    ):
        colunas = base[["x", "margem"]]
        if chave:
            colunas = colunas - base.groupby(chave)[["x", "margem"]].transform("mean")
        b, r = inclinacao(colunas, "margem")
        print(f"{rotulo:21s} {len(base)} seções inclinação={b:+.3f} correlação={r:+.3f}")
    print("teste em nível, 2º turno: fatia de Lula nos válidos contra comparecimento")
    validas = d[d.fatia.notna()]
    dentro = validas[["nivel", "fatia"]] - validas.groupby(["uf", "mun", "z"])[["nivel", "fatia"]].transform("mean")
    for rotulo, base in (("país", validas), ("na zona", dentro)):
        b, r = inclinacao(base, "fatia", "nivel")
        print(f"{rotulo:8s} inclinação={b:+.3f} correlação={r:+.3f}")
    print(f"seções com comparecimento de 99% ou mais: {(d.nivel >= 99).sum()}")
    print()
