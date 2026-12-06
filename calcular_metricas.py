# -*- coding: utf-8 -*-
"""
Calcula P@1 e R@1 por artigo-semente a partir de dados/ranking.csv.

Uso:
    python calcular_metricas.py [ranking.csv] [saida.csv]

Definições:
  P@1 = 1 se o documento na posição 1 do BM25 foi julgado relevante (relevance = 1), senão 0.
  R@1 = P@1 / (número de documentos relevantes entre os dez primeiros);
        vale 0 quando nenhum dos dez é relevante.
O julgamento de relevância cobre apenas os dez primeiros documentos de cada consulta.
"""

import sys

import pandas as pd

ENTRADA = sys.argv[1] if len(sys.argv) > 1 else "dados/ranking.csv"
SAIDA = sys.argv[2] if len(sys.argv) > 2 else "metricas_p1_r1.csv"

# O identificador deve ser lido como texto (3.20 e 3.2 são documentos diferentes)
df = pd.read_csv(ENTRADA, dtype={"candidate_document": str})

resultados = []
for seed_id, grupo in df.groupby("seed_id"):
    topo = grupo.loc[grupo["rank"] == 1].iloc[0]
    p1 = 1 if topo["relevance"] == 1 else 0
    relevantes = int((grupo["relevance"] == 1).sum())
    r1 = p1 / relevantes if relevantes > 0 else 0
    resultados.append({
        "seed_id": seed_id,
        "top1_documento": topo["candidate_document"],
        "P@1": p1,
        "relevantes_no_top10": relevantes,
        "R@1": round(r1, 3),
    })

res = pd.DataFrame(resultados)
print(res.to_string(index=False))
print(f"\nP@1 médio: {res['P@1'].mean():.3f}")
print(f"R@1 médio: {res['R@1'].mean():.3f}")
res.to_csv(SAIDA, index=False, encoding="utf-8")
print(f"\nResultados salvos em {SAIDA}")
