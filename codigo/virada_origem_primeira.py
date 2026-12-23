# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Primeira estimativa da origem dos votos novos. O artigo NÃO usa estes números.

A conta não obriga os totais de cada destino a fechar e dá cerca de metade dos eleitores de Caiado e de Renan Santos para
Lula. A segunda conta, virada_origem.py, fecha os totais e inclui a abstenção; é ela que o artigo cita. Esta fica
publicada para mostrar quanto o resultado depende do método.

Dependências fora da biblioteca padrão: requirements-virada.txt. Entradas: docs/virada.md.
Uso, a partir da raiz: python3 codigo/virada_origem_primeira.py
Autor: Carlos Ulisses Flores, https://orcid.org/0000-0002-6034-7765
"""

import duckdb
import numpy as np
from scipy.optimize import lsq_linear

d = (
    duckdb.sql("select * from 'brutos/derivados/secoes_2026.parquet' where t1>0 and t2>0")
    .df()
    .astype({k: float for k in "l1 f1 cury renan caiado zema bn1 t1 l2 f2 bn2 t2".split()})
)
d["dir"] = d.renan + d.caiado + d.zema
d["out"] = d.t1 - d.l1 - d.f1 - d.bn1 - d.cury - d.dir
d["dl"] = d.l2 - d.l1
d["df"] = d.f2 - d.f1
d["dt"] = d.t2 - d.t1
print(
    "secoes",
    len(d),
    "| Lula caiu em",
    int((d.dl < 0).sum()),
    "| Flavio caiu em",
    int((d["df"] < 0).sum()),
    "votos perdidos por Flavio nelas",
    d["df"][d["df"] < 0].sum(),
)
# limite por secao: ganho de Lula que nao cabe em cury+outros+brancos/nulos do 1o + comparecimento novo liquido
nd = d.cury + d.out + d.bn1 + d.dt.clip(lower=0)
ex = (d.dl - nd).clip(lower=0)
print("excesso liquido por secao (minimo vindo de direita ou Flavio), soma", ex.sum(), "secoes", int((ex > 0).sum()))
ex2 = (d.dl - nd - d.dir).clip(lower=0)
print("idem, mesmo dando toda a direita menor a Lula: so cabe Flavio->Lula (saldo)", ex2.sum(), "secoes", int((ex2 > 0).sum()))
# 'pessoas trocadas' so por comparecimento: sensibilidade
g = d.groupby("uf")[["l1", "f1", "cury", "dir", "out", "bn1", "t1", "l2", "f2", "bn2", "t2", "dl", "df", "dt"]].sum()
g["p1"] = 100 * g.l1 / (g.t1 - g.bn1)
g["p2"] = 100 * g.l2 / (g.l2 + g.f2)
g["var"] = g.p2 - g.p1
g["margem1"] = g.l1 - g.f1
g["margem2"] = g.l2 - g.f2
g["dm"] = g.margem2 - g.margem1
print(
    g[["p1", "p2", "var", "dl", "df", "dt", "dir", "cury", "margem1", "margem2", "dm"]]
    .round(1)
    .sort_values("dm", ascending=False)
    .to_string()
)
# regressao ecologica por UF, linhas: origem -> Lula2, Flavio2, BN2, (resto = nao votou); abstencao via dt nao observada aqui
O = ["l1", "f1", "cury", "renan", "caiado", "zema", "out", "bn1"]
tot = {o: np.zeros(3) for o in O}
for _uf, x in d.groupby("uf"):
    X = x[O].to_numpy()
    w = 1 / np.sqrt(x.t1.to_numpy())
    X = np.c_[X, np.ones(len(x))]
    for j, y in enumerate(["l2", "f2", "bn2"]):
        lb = [0] * len(O) + [-1e3]
        ub = [1] * len(O) + [1e3]
        r = lsq_linear(X * w[:, None], x[y].to_numpy() * w, bounds=(lb, ub)).x
        for k, o in enumerate(O):
            tot[o][j] += r[k] * x[o].sum()
s = d[O].sum()
print("\nregressao por UF: fracao de cada origem no 2o turno (Lula, Flavio, branco/nulo)")
for o in O:
    print(o, int(s[o]), (tot[o] / s[o]).round(3))
