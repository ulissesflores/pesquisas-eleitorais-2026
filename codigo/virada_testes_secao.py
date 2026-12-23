# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Testes por seção: votos contra eleitores, modelo de urna, votação extrema e comparação com 2022.

Saída: tabelas na tela (resultados/virada_testes_secao.txt) e brutos/derivados/secoes_completo.parquet.
A contagem de seções com 99% ou mais não é usada no artigo.

Dependências fora da biblioteca padrão: requirements-virada.txt. Entradas: docs/virada.md.
Uso, a partir da raiz: python3 codigo/virada_testes_secao.py
Autor: Carlos Ulisses Flores, https://orcid.org/0000-0002-6034-7765
"""

import duckdb

c = duckdb.connect()
c.execute("set memory_limit='8GB'; set threads=4")
R = "read_csv('brutos/tmp/%s',delim=';',quote='\"',header=true,encoding='latin-1',all_varchar=true)"
c.execute(f"""create table v22 as select SG_UF uf, CD_MUNICIPIO::int mun, NR_ZONA::int z, NR_SECAO::int s,
 coalesce(sum(QT_VOTOS::int) filter (NR_TURNO='1' and NR_VOTAVEL='13'),0) l1, coalesce(sum(QT_VOTOS::int) filter (NR_TURNO='1' and NR_VOTAVEL='22'),0) b1,
 coalesce(sum(QT_VOTOS::int) filter (NR_TURNO='1' and NR_VOTAVEL in ('95','96')),0) bn1, coalesce(sum(QT_VOTOS::int) filter (NR_TURNO='1'),0) t1,
 coalesce(sum(QT_VOTOS::int) filter (NR_TURNO='2' and NR_VOTAVEL='13'),0) l2, coalesce(sum(QT_VOTOS::int) filter (NR_TURNO='2' and NR_VOTAVEL='22'),0) b2,
 coalesce(sum(QT_VOTOS::int) filter (NR_TURNO='2' and NR_VOTAVEL in ('95','96')),0) bn2, coalesce(sum(QT_VOTOS::int) filter (NR_TURNO='2'),0) t2
 from {R % "votacao_secao_2022_BR.csv"} where CD_CARGO='1' group by all""")
c.execute("create view v26 as select * from 'brutos/derivados/secoes_2026.parquet'")
for y in ("2026_BR", "2022_BRASIL"):
    c.execute(f"""create table d{y[:4]} as select SG_UF uf, CD_MUNICIPIO::int mun, NR_ZONA::int z, NR_SECAO::int s, NR_TURNO::int t, max(QT_APTOS::int) ap, max(QT_COMPARECIMENTO::int) comp, any_value(DS_MODELO_URNA) ue, any_value(DS_ORIGEM_VOTO) orig, max(try_strptime(DT_RECEBIMENTO_BU_HOR_TSE,'%d/%m/%Y %H:%M:%S')) rec
    from {R % ("detalhe_votacao_secao_" + y + ".csv")} where DS_CARGO='Presidente' group by all""")
q = lambda s: print(c.sql(s).df().to_string(), "\n")
print("--- 2022: totais")
q(
    "select sum(l1),sum(b1),sum(t1)-sum(l1)-sum(b1)-sum(bn1) outros,sum(bn1),sum(t1),sum(l2),sum(b2),sum(bn2),sum(t2), count(*) from v22"
)
print("--- detalhe 2026")
q("select t,count(*),sum(ap),sum(comp),sum((comp>ap)::int) mais_que_aptos,count(rec) from d2026 group by t order by t")
q("select t,count(*),sum(ap),sum(comp),sum((comp>ap)::int) mais_que_aptos from d2022 group by t order by t")
print("--- origem do voto")
q("select t,orig,count(*) from d2026 group by all order by 1,3 desc")
print("--- extremos: secoes com 50+ validos onde um candidato tem >=99%")
q("""select '2026 t1' k,sum((l1>=.99*(t1-bn1))::int) lula,sum((f1>=.99*(t1-bn1))::int) dir from v26 where t1-bn1>=50 union all
select '2026 t2',sum((l2>=.99*(l2+f2))::int),sum((f2>=.99*(l2+f2))::int) from v26 where l2+f2>=50 union all
select '2022 t2',sum((l2>=.99*(l2+b2))::int),sum((b2>=.99*(l2+b2))::int) from v22 where l2+b2>=50""")
print("--- aumento de comparecimento da secao contra ganho de margem de Lula")
q("""with x as (select v.*, d.ap, 100.0*(t2-t1)/d.ap dc, 100.0*((l2-f2)-(l1-f1))/d.ap dm from v26 v join d2026 d on (v.uf,v.mun,v.z,v.s)=(d.uf,d.mun,d.z,d.s) and d.t=2 where d.ap>=50)
select ntile, count(*) n, round(avg(dc),2) dcomp_pp, round(avg(dm),2) dmargem_pp from (select *, ntile(10) over (order by dc, uf, mun, z, s) ntile from x) group by ntile order by ntile""")
print("--- modelo de urna: ganho de Lula (pp dos validos) dentro do mesmo municipio e zona")
q("""with x as (select v.uf,v.mun,v.z,d.ue,100.0*v.l2/(v.l2+v.f2)-100.0*v.l1/(v.t1-v.bn1) g, 100.0*v.l2/(v.l2+v.f2) p2 from v26 v join d2026 d on (v.uf,v.mun,v.z,v.s)=(d.uf,d.mun,d.z,d.s) and d.t=2 where v.l2+v.f2>=50 and v.t1-v.bn1>=50),
m as (select *, g-avg(g) over (partition by uf,mun,z) gd, p2-avg(p2) over (partition by uf,mun,z) pd from x)
select ue,count(*) n, round(avg(g),2) ganho_bruto, round(avg(gd),3) ganho_dentro_zona, round(stddev(gd)/sqrt(count(*)),3) ep, round(avg(pd),3) nivel_dentro_zona from m group by ue order by 1""")
print("--- 2022 x 2026 por secao pareada: correlacao do voto de Lula no 2o turno")
q(
    """select count(*) n, corr(100.0*a.l2/(a.l2+a.f2),100.0*b.l2/(b.l2+b.b2)) r, sum(a.l2)*100.0/sum(a.l2+a.f2) l26, sum(b.l2)*100.0/sum(b.l2+b.b2) l22 from v26 a join v22 b using (uf,mun,z,s) where a.l2+a.f2>=50 and b.l2+b.b2>=50"""
)
print("--- por UF: 2o turno 2022 e 2026")
q(
    """select uf, round(100.0*b.l/(b.l+b.b),2) l22, round(100.0*a.l/(a.l+a.f),2) l26, round(100.0*a.l/(a.l+a.f)-100.0*b.l/(b.l+b.b),2) dif from (select uf,sum(l2) l,sum(f2) f from v26 group by uf) a join (select uf,sum(l2) l,sum(b2) b from v22 group by uf) b using (uf) order by dif, uf"""
)
print("--- hora de recebimento do BU, 2o turno")
q(
    "select date_trunc('hour',rec) h,count(*) n,round(sum(v.l2)*100.0/sum(v.l2+v.f2),2) lula from d2026 d join v26 v on (v.uf,v.mun,v.z,v.s)=(d.uf,d.mun,d.z,d.s) where d.t=2 group by 1 order by 1"
)

c.execute("""copy (select v.*, d1.ap ap1, d2.ap ap2, d2.ue, b.l1 l1_22,b.b1 b1_22,b.bn1 bn1_22,b.t1 t1_22,b.l2 l2_22,b.b2 b2_22 from v26 v
 left join d2026 d1 on v.uf=d1.uf and v.mun=d1.mun and v.z=d1.z and v.s=d1.s and d1.t=1
 left join d2026 d2 on v.uf=d2.uf and v.mun=d2.mun and v.z=d2.z and v.s=d2.s and d2.t=2
 left join v22 b on v.uf=b.uf and v.mun=b.mun and v.z=b.z and v.s=b.s) to 'brutos/derivados/secoes_completo.parquet'""")
c.execute("copy v22 to 'brutos/derivados/secoes_2022.parquet'")
