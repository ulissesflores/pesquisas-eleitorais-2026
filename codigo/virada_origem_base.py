# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Base da segunda conta: votos, aptos e comparecimento por seção, 2026 e 2022, com conferência dos totais.

Escrita do zero, sem partir da primeira. Saída: brutos/tmp/2026.parquet e 2022.parquet.

Dependências fora da biblioteca padrão: requirements-virada.txt. Entradas: docs/virada.md.
Uso, a partir da raiz: python3 codigo/virada_origem_base.py
Autor: Carlos Ulisses Flores, https://orcid.org/0000-0002-6034-7765
"""

import duckdb as db
import zipfile
import pathlib

p = pathlib.Path("brutos/tmp")
db.sql("set threads=5")
for y in [2026, 2022]:

    def read(pre, y=y):
        name = f"{pre}votacao_secao_{y}_BR.csv"
        with zipfile.ZipFile(f"brutos/{pre}votacao_secao_{y}" + ("" if pre else "_BR") + ".zip") as z:
            if not (p / name).exists():
                z.extract(name, p)
        return f"read_csv('{p / name}',encoding='latin-1',delim=';',header=true,auto_detect=true,all_varchar=true)"

    k = "SG_UF uf,CD_MUNICIPIO::int m,NR_ZONA::int z,NR_SECAO::int s,NR_TURNO::int t"
    a = read("detalhe_")
    b = read("")
    db.sql(f"create or replace table raw as select {k},NR_VOTAVEL::int n,QT_VOTOS::int q from {b} where CD_CARGO='1'")
    print(db.sql("select t,n,sum(q) from raw group by all order by t,n").fetchall())
    cols = ",".join(
        f"sum(if({cond},q,0))::int {label}"
        for cond, label in zip(
            ["n=13", "n=22", "n=70", "n=14", "n=55", "n=30", "n in (95,96)"], "l f c r h j bn".split(), strict=True
        )
    )
    d = db.sql(f"""with v as (select uf,m,z,s,t,{cols},sum(q)::int total from raw group by all),
 a as (select {k},NM_MUNICIPIO nm,QT_APTOS::int ap,QT_COMPARECIMENTO::int co,DS_MODELO_URNA ue from {a} where CD_CARGO='1')
 select * from a full join v using(uf,m,z,s,t)""").df()
    assert not d.co.isna().any() and (d.co == d.total.fillna(0)).all() and (d.co <= d.ap).all()
    d.fillna(0).to_parquet(p / f"{y}.parquet")
