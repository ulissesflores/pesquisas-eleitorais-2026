# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""Ganho de Lula contra o aumento médio por família, por município, em várias especificações.

Teste exploratório, criado no meio da análise e fora do plano. O coeficiente muda com os controles, e em parte das
especificações não se distingue de zero; por isso o artigo não dá número. O mesmo aumento é testado contra a virada de
2022, quando ele não existia.
Saída: tabela na tela (resultados/virada_reajuste.txt).

Dependências fora da biblioteca padrão: requirements-virada.txt. Entradas: docs/virada.md.
Uso, a partir da raiz: python3 codigo/virada_reajuste.py
Autor: Carlos Ulisses Flores, https://orcid.org/0000-0002-6034-7765
"""

import pandas as pd
import numpy as np

m = pd.read_parquet("brutos/derivados/municipios.parquet")
m["v9"] = m.val9 / m.fam9
m["pp"] = 100 * m.reaj / m.v9
m["reaj"] = m.val10 / m.fam10 - m.v9
m["bn22"] = 100 * m.bn1p / m.t1p
m["s1q"] = m.s1**2
m["s1pq"] = m.s1p**2
m["dif"] = m.g - m.g22


def reg(y, xs, w="ap"):
    d = m.dropna(subset=[y] + xs)
    W = d[w].to_numpy(float)
    X = np.c_[d[xs].to_numpy(float), pd.get_dummies(d.uf).to_numpy(float)]
    Y = d[y].to_numpy(float)
    I = np.linalg.inv(X.T @ (X * W[:, None]))
    b = I @ (X.T @ (W * Y))
    e = Y - X @ b
    M = 0
    for _, ix in d.groupby("uf").indices.items():
        u = X[ix].T @ (W[ix] * e[ix])
        M = M + np.outer(u, u)
    se = np.sqrt(np.diag(I @ M @ I) * 27 / 26)
    print(f"{y:5s} {xs[0]}={b[0]:+.4f} (ep {se[0]:.4f}, t {b[0] / se[0]:+.1f}) | ", " ".join(xs))


c26 = ["pb", "xf1", "xcury", "xrenan", "xcaiado", "xzema", "bn", "lp"]
c22 = ["pb", "s1p", "b1ps", "bn22", "lp"]
print("corr reaj x valor de set: %.2f" % m[["reaj", "v9"]].corr().iloc[0, 1], "| desvio do reaj %.1f" % m.reaj.std())
reg("g", ["reaj", "v9"] + c26)
reg("g", ["reaj"] + c26)
reg("g22", ["reaj", "v9"] + c22)
reg("g22", ["reaj"] + c22)
reg("g", ["reaj", "v9"] + c26 + ["g22"])
reg("g", ["reaj", "v9", "pb", "s1", "s1q", "bn", "lp"])
reg("g22", ["reaj", "v9", "pb", "s1p", "s1pq", "bn22", "lp"])
reg("s1", ["reaj", "v9", "pb", "s1p", "b1ps", "lp"])
reg("pp", ["v9", "pb", "lp"])
