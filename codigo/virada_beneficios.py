# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Ganho de Lula entre os turnos contra a cobertura do Bolsa Família, por município; o mesmo em 2022.

Saída: tabelas na tela (resultados/virada_beneficios.txt) e brutos/derivados/municipios.parquet.

Dependências fora da biblioteca padrão: requirements-virada.txt. Entradas: docs/virada.md.
Uso, a partir da raiz: python3 codigo/virada_beneficios.py
Autor: Carlos Ulisses Flores, https://orcid.org/0000-0002-6034-7765
"""

import json
import unicodedata
import re
import duckdb
import numpy as np
import pandas as pd


def nz(s):
    s = unicodedata.normalize("NFKD", s).encode("ascii", "ignore").decode().upper()
    return re.sub(r"[^A-Z0-9]", "", s)


ib = pd.DataFrame(
    [
        (m["municipio-id"], nz(m["municipio-nome"]), m["UF-sigla"], m["regiao-sigla"])
        for m in json.load(open("brutos/ibge_municipios.json"))
    ],
    columns=["ibge", "k", "uf", "reg"],
)


def mds(m, ks):
    d = json.load(open(f"brutos/mds_{m}.json"))["response"]["docs"]
    return pd.DataFrame(
        [[int(str(x["codigo_ibge"])[:6])] + [float(x.get(k) or 0) for k in ks] for x in d],
        columns=["i6"] + [f"{k}_{m}" for k in ks],
    ).set_index("i6")


B = mds(
    "202609",
    [
        "qtd_familias_beneficiarias_bolsa_familia_i",
        "valor_repassado_bolsa_familia_f",
        "qtd_pessoas_beneficiarias_bolsa_familia_i",
        "populacao_estimada_ibge_ano_i",
    ],
).join(mds("202610", ["valor_repassado_bolsa_familia_f", "qtd_familias_beneficiarias_bolsa_familia_i"]))
B.columns = ["fam9", "val9", "pes9", "pop", "val10", "fam10"]
v = duckdb.sql(
    """select uf,mun,any_value(nm) nm,sum(l1) l1,sum(f1) f1,sum(cury) cury,sum(renan) renan,sum(caiado) caiado,sum(zema) zema,sum(bn1) bn1,sum(t1) t1,sum(l2) l2,sum(f2) f2,sum(t2) t2,sum(ap2) ap from 'brutos/derivados/secoes_completo.parquet' where uf<>'ZZ' group by uf,mun"""
).df()
p = duckdb.sql(
    """select uf,mun,sum(l1) l1p,sum(b1) b1p,sum(bn1) bn1p,sum(t1) t1p,sum(l2) l2p,sum(b2) b2p from 'brutos/derivados/secoes_2022.parquet' where uf<>'ZZ' group by uf,mun"""
).df()
v["k"] = v.nm.map(nz)
m = v.merge(ib, on=["uf", "k"], how="left")
falta = m[m.ibge.isna()]
print("sem par de nome:", len(falta), falta[["uf", "nm"]].sort_values(["uf", "nm"]).values.tolist()[:60])
m = m.dropna(subset=["ibge"])
m["i6"] = m.ibge.astype(int) // 10
m = m.merge(B, left_on="i6", right_index=True).merge(p, on=["uf", "mun"])
print("municipios", len(m), "aptos cobertos %.1f%%" % (100 * m.ap.sum() / v.ap.sum()))
val1 = m.t1 - m.bn1
m["s1"] = 100 * m.l1 / val1
m["s2"] = 100 * m.l2 / (m.l2 + m.f2)
m["g"] = m.s2 - m.s1
m["gf"] = 100 * m.f2 / (m.l2 + m.f2) - 100 * m.f1 / val1
m["dm"] = m.g - m.gf
m["pb"] = 100 * m.pes9 / m["pop"]
m["reaj"] = (m.val10 - m.val9) / m.fam9
m["g22"] = 100 * m.l2p / (m.l2p + m.b2p) - 100 * m.l1p / (m.t1p - m.bn1p)
m["g22b"] = 100 * m.b2p / (m.l2p + m.b2p) - 100 * m.b1p / (m.t1p - m.bn1p)
m["dm22"] = m.g22 - m.g22b
m["s1p"] = 100 * m.l1p / (m.t1p - m.bn1p)
m["b1ps"] = 100 * m.b1p / (m.t1p - m.bn1p)
for o in ("cury", "renan", "caiado", "zema", "f1"):
    m["x" + o] = 100 * m[o] / val1
m["dt"] = 100 * (m.t2 - m.t1) / m.ap
m["bn"] = 100 * m.bn1 / m.t1
m["lp"] = np.log(m.ap)
print(
    "PBF total set %.2f bi, out %.2f bi, por familia %.0f -> %.0f"
    % (B.val9.sum() / 1e9, B.val10.sum() / 1e9, B.val9.sum() / B.fam9.sum(), B.val10.sum() / B.fam10.sum())
)


def reg(y, xs, cl="uf", w="ap", d=m):
    d = d.dropna(subset=[y] + xs)
    W = d[w].to_numpy(float)
    X = np.c_[d[xs].to_numpy(float), pd.get_dummies(d.uf).to_numpy(float)]
    Y = d[y].to_numpy(float)
    A = X.T @ (X * W[:, None])
    b = np.linalg.solve(A, X.T @ (W * Y))
    e = Y - X @ b
    M = np.zeros_like(A)
    for _, ix in d.groupby(cl).indices.items():
        u = X[ix].T @ (W[ix] * e[ix])
        M += np.outer(u, u)
    I = np.linalg.inv(A)
    se = np.sqrt(np.diag(I @ M @ I) * 27 / 26)
    r = 1 - (W * e**2).sum() / (W * (Y - np.average(Y, weights=W)) ** 2).sum()
    print(y, "~", " ".join(xs), "| R2 %.2f |" % r, " ".join(f"{x}={b[i]:.4f} ({se[i]:.4f})" for i, x in enumerate(xs[:3])))


ctl = ["xf1", "xcury", "xrenan", "xcaiado", "xzema", "bn", "lp"]
print("\n-- variacao da margem de Lula (pp dos validos), pesos=aptos, efeito fixo de UF, erro agrupado por UF")
reg("dm", ["pb"])
reg("dm", ["pb"] + ctl)
reg("dm", ["pb", "dt"] + ctl)
reg("g", ["pb"] + ctl)
reg("dt", ["pb"] + ctl)
print("-- 2022, mesma conta (governo era Bolsonaro)")
reg("dm22", ["pb"])
reg("dm22", ["pb", "s1p", "b1ps", "lp"])
print("-- diferenca do 2o turno 2026 - 2022")
m["d22"] = m.s2 - 100 * m.l2p / (m.l2p + m.b2p)
m["p22"] = 100 * m.l2p / (m.l2p + m.b2p)
m["d1"] = m.s1 - m.s1p
reg("d22", ["pb"])
reg("d22", ["pb", "p22", "lp"])
reg("d1", ["pb", "s1p", "lp"])
m["q"] = pd.qcut(m.pb, 5, labels=False) + 1
z = m.groupby("q").apply(
    lambda d: pd.Series(
        {
            "mun": len(d),
            "pbf_pct_pop": 100 * d.pes9.sum() / d["pop"].sum(),
            "lula1": 100 * d.l1.sum() / (d.t1 - d.bn1).sum(),
            "lula2": 100 * d.l2.sum() / (d.l2 + d.f2).sum(),
            "l22_1": 100 * d.l1p.sum() / (d.t1p - d.bn1p).sum(),
            "l22_2": 100 * d.l2p.sum() / (d.l2p + d.b2p).sum(),
            "dl_mi": (d.l2 - d.l1).sum() / 1e6,
            "df_mi": (d.f2 - d.f1).sum() / 1e6,
            "outros1": 100 * (1 - (d.l1 + d.f1).sum() / (d.t1 - d.bn1).sum()),
            "dcomp": 100 * (d.t2 - d.t1).sum() / d.ap.sum(),
        }
    ),
    include_groups=False,
)
z["ganho"] = z.lula2 - z.lula1
z["margem_mi"] = z.dl_mi - z.df_mi
print(z.round(2).to_string())
m.to_parquet("brutos/derivados/municipios.parquet")
