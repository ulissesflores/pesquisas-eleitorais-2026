# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Votos para presidente por seção, nos dois turnos de 2026.

Saída: brutos/derivados/secoes_2026.parquet e os totais na tela. Roda antes de todos os outros roteiros virada_*.

Dependências fora da biblioteca padrão: requirements-virada.txt. Entradas: docs/virada.md.
Uso, a partir da raiz: python3 codigo/virada_secoes.py
Autor: Carlos Ulisses Flores, https://orcid.org/0000-0002-6034-7765
"""

from pathlib import Path
import zipfile
import duckdb

for pasta in ("brutos/tmp", "brutos/derivados", "resultados"):
    Path(pasta).mkdir(parents=True, exist_ok=True)
for z, n in (
    ("votacao_secao_2026_BR", "votacao_secao_2026_BR"),
    ("votacao_secao_2022_BR", "votacao_secao_2022_BR"),
    ("detalhe_votacao_secao_2026", "detalhe_votacao_secao_2026_BR"),
    ("detalhe_votacao_secao_2022", "detalhe_votacao_secao_2022_BRASIL"),
):
    if not Path(f"brutos/tmp/{n}.csv").exists():
        zipfile.ZipFile(f"brutos/{z}.zip").extract(f"{n}.csv", "brutos/tmp")
c = duckdb.connect()
c.execute("set memory_limit='6GB'; set threads=4")
c.execute("""create table raw as select SG_UF uf, CD_MUNICIPIO mun, NM_MUNICIPIO nm, NR_ZONA z, NR_SECAO s, NR_LOCAL_VOTACAO loc, NR_TURNO t, CD_CARGO cg, NR_VOTAVEL n, NM_VOTAVEL nv, QT_VOTOS q
 from read_csv('brutos/tmp/votacao_secao_2026_BR.csv',delim=';',quote='"',header=true,encoding='latin-1')""")
print(c.sql("select t,cg,n,nv,sum(q) q,count(*) from raw group by all order by t,q desc").df().to_string())
c.execute("""create table v as select uf,mun,any_value(nm) nm,z,s,any_value(loc) loc,
 coalesce(sum(q) filter (t=1 and n=13),0) l1, coalesce(sum(q) filter (t=1 and n=22),0) f1,
 coalesce(sum(q) filter (t=1 and nv like '%CURY%'),0) cury, coalesce(sum(q) filter (t=1 and nv like 'RENAN%'),0) renan,
 coalesce(sum(q) filter (t=1 and nv like '%CAIADO%'),0) caiado, coalesce(sum(q) filter (t=1 and nv like '%ZEMA%'),0) zema,
 coalesce(sum(q) filter (t=1 and n in (95,96)),0) bn1, coalesce(sum(q) filter (t=1),0) t1,
 coalesce(sum(q) filter (t=2 and n=13),0) l2, coalesce(sum(q) filter (t=2 and n=22),0) f2,
 coalesce(sum(q) filter (t=2 and n in (95,96)),0) bn2, coalesce(sum(q) filter (t=2),0) t2
 from raw where cg=1 group by uf,mun,z,s""")
c.execute("copy v to 'brutos/derivados/secoes_2026.parquet'")
print(
    c.sql(
        "select count(*) n, sum(l1),sum(f1),sum(cury),sum(renan),sum(caiado),sum(zema),sum(bn1),sum(t1),sum(l2),sum(f2),sum(bn2),sum(t2), count(*) filter (t1=0) so2, count(*) filter (t2=0) so1 from v"
    )
    .df()
    .T.to_string()
)
