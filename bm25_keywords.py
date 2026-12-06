# -*- coding: utf-8 -*-
"""
Ranking BM25 com as palavras-chave de cada artigo-semente como consulta.

Uso:
    python bm25_keywords.py [pasta_dos_textos] [saida.csv]

Padrões:
    pasta_dos_textos = Referencias_txt   (um arquivo .txt por documento, nomeado
                                          com o identificador: 1.56.txt, 3.20.txt ...)
    saida.csv        = ranking_bm25.csv

Os textos completos NÃO fazem parte deste repositório (direitos autorais).
Para reconstruí-los, use os DOIs de dados/artigos_sementes.csv e o identificador
semente.referência (ex.: 1.56 = referência 56 do artigo-semente 1).

Configuração do BM25: BM25Okapi (rank_bm25), parâmetros padrão; minúsculas,
tokenização do NLTK para português, remoção de stopwords e de tokens não alfanuméricos.
"""

import os
import sys

import nltk
import numpy as np
import pandas as pd
from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from rank_bm25 import BM25Okapi

SEMENTES_CSV = os.path.join("dados", "artigos_sementes.csv")
TEXTOS_DIR = sys.argv[1] if len(sys.argv) > 1 else "Referencias_txt"
SAIDA_CSV = sys.argv[2] if len(sys.argv) > 2 else "ranking_bm25.csv"
TOP_N = 10

# Baixa os recursos do NLTK só se ainda não existirem
for recurso, caminho in [("stopwords", "corpora/stopwords"),
                         ("punkt", "tokenizers/punkt"),
                         ("punkt_tab", "tokenizers/punkt_tab")]:
    try:
        nltk.data.find(caminho)
    except LookupError:
        nltk.download(recurso, quiet=True)

STOP_WORDS = set(stopwords.words("portuguese"))


def tokenizar(texto):
    palavras = word_tokenize(texto.lower(), language="portuguese")
    return [p for p in palavras if p.isalnum() and p not in STOP_WORDS]


def carregar_textos(pasta):
    docs = {}
    for nome in sorted(os.listdir(pasta)):
        if nome.endswith(".txt"):
            with open(os.path.join(pasta, nome), "r", encoding="utf-8", errors="ignore") as f:
                docs[nome[:-4]] = f.read()  # identificador sem ".txt"
    return docs


sementes = pd.read_csv(SEMENTES_CSV, dtype=str)
textos = carregar_textos(TEXTOS_DIR)
ids = list(textos.keys())
print(f"Documentos candidatos carregados: {len(ids)}")

bm25 = BM25Okapi([tokenizar(t) for t in textos.values()])

linhas = []
for _, s in sementes.iterrows():
    consulta = str(s["palavras_chave"]).strip()          # palavras-chave separadas por ';'
    tokens = tokenizar(" ".join(k.strip() for k in consulta.split(";")))
    scores = bm25.get_scores(tokens)
    ordem = np.argsort(scores)[::-1][:TOP_N]
    for posicao, i in enumerate(ordem, start=1):
        linhas.append({
            "seed_id": int(s["seed_id"]),
            "query": consulta,
            "candidate_document": ids[i],
            "bm25_score": scores[i],
            "rank": posicao,
        })

pd.DataFrame(linhas).to_csv(SAIDA_CSV, index=False, encoding="utf-8")
print(f"Ranking salvo em {SAIDA_CSV} ({len(linhas)} linhas)")
print("A coluna 'relevance' (1 / -1) é o julgamento manual; ver dados/ranking.csv.")
