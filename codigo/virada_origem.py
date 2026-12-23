# SPDX-License-Identifier: GPL-3.0-or-later
# Copyright 2026 Carlos Ulisses Flores (Codex Hash Ltda.)
"""De onde vieram os votos do segundo turno: a estimativa citada no artigo.

Para cada estado, acha as taxas entre 0 e 1 que levam cada origem do primeiro turno (candidatos, brancos e nulos,
abstenção) a cada destino do segundo. As taxas de cada origem somam 100% e os totais do estado fecham. Supõe que os
eleitores de um candidato se dividem do mesmo jeito em todas as seções do estado: é estimativa, não contagem.
Intervalos por reamostragem de zonas. Esta conta foi feita depois da primeira (virada_origem_primeira.py), já com os
dados abertos; o porquê está em docs/virada.md.

Saída: resultados/virada_origem.tsv. Com --tamanho-constante, usa só as seções com o mesmo número de eleitores nos dois
turnos e grava resultados/virada_origem_constante.tsv, para conferência.

Dependências fora da biblioteca padrão: requirements-virada.txt. Entradas: docs/virada.md.
Uso, a partir da raiz: python3 codigo/virada_origem.py
Autor: Carlos Ulisses Flores, https://orcid.org/0000-0002-6034-7765
"""

import sys
import numpy as np
import pandas as pd
from scipy.optimize import minimize

rng = np.random.default_rng(731)
d = pd.read_parquet("brutos/tmp/2026.parquet")
d["a"] = d.ap - d.co
d["o"] = d.co - d[["l", "f", "c", "r", "h", "j", "bn"]].sum(axis=1)
v = d.pivot(index=["uf", "m", "z", "s"], columns="t")
print(v.ap.describe(), (v.ap[1] != v.ap[2]).sum(), flush=True)
CONSTANTE = "--tamanho-constante" in sys.argv
if CONSTANTE:
    v = v[(v.ap[1] > 0) & (v.ap[1] == v.ap[2])]
else:  # seção que mudou de tamanho: vale o maior, e a diferença entra como abstenção
    for t in (1, 2):
        v["a", t] += v.ap.max(axis=1) - v.ap[t]
orig = "l f c r h j o bn a".split()
dest = "l f bn a".split()


# Quadratic objective in flows per origin. Preserve destination totals exactly.
def fit(M):
    G = M[:9, :9] / M[:9, :9].sum()
    H = M[:9, 9:] / M[:9, :9].sum()
    w = G.sum(1)
    y = H.sum(0)
    A = np.vstack([np.kron(np.eye(9), np.ones(4)), np.kron(w, np.eye(4))[:3]])
    b = np.r_[np.ones(9), y[:3]]

    def fun(x):
        P = x.reshape(9, 4)
        return 500 * np.sum(P * (G @ P / 2 - H)), 500 * (G @ P - H).ravel()

    res = minimize(
        fun,
        np.tile(y, 9),
        jac=True,
        method="SLSQP",
        bounds=[(0, 1)] * 36,
        constraints=dict(type="eq", fun=lambda x: A @ x - b, jac=lambda x: A),
        options=dict(ftol=1e-9, maxiter=300),
    )
    if not res.success:
        raise ValueError(res.message, res.fun)
    assert abs(A @ res.x - b).max() < 1e-7
    return res.x.reshape(9, 4)


rows = []
total = 0
for uf, x in v.groupby(level=0):
    X = x.xs(1, axis=1, level=1)[orig].to_numpy(float)
    Y = x.xs(2, axis=1, level=1)[dest].to_numpy(float)
    Z = np.c_[X, Y] / np.sqrt(X.sum(1)[:, None])
    blocks = np.array([Z[i].T @ Z[i] for i in x.groupby(level=["m", "z"]).indices.values()])
    n = len(blocks)
    P = np.array([fit(blocks.sum(0))] + [fit(blocks[rng.integers(n, size=n)].sum(0)) for _ in range(100)])
    F = P * X.sum(0)[None, :, None]
    total += F
    print(uf, n, F[0, :, 0].round(), flush=True)
    rows.append((uf, n, P, F))
rows.append(("BR", 0, total / total.sum(2, keepdims=True), total))
out = []
for uf, n, P, F in rows:
    for i, o in enumerate(orig):
        for j, t in enumerate(dest):
            out.append(
                [
                    uf,
                    n,
                    o,
                    t,
                    P[0, i, j],
                    *np.percentile(P[1:, i, j], [2.5, 97.5]),
                    F[0, i, j],
                    *np.percentile(F[1:, i, j], [2.5, 97.5]),
                ]
            )
pd.DataFrame(out, columns="uf blocos origem destino taxa inf sup votos baixo alto".split()).to_csv(
    "resultados/virada_origem" + "_constante" * CONSTANTE + ".tsv", sep="\t", index=False
)
