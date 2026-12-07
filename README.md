# Corpus Biomédico em Português — SciELO

Coleta e organização de revisões sistemáticas biomédicas em português para construção de um corpus destinado a experimentos de Recuperação de Informação e modelos de linguagem.

Artigo: Um Corpus Biomédico em Português para Recuperação de Informação (Linguamática). Dataset (consultas, ranking e julgamentos de relevância): https://huggingface.co/datasets/Helenice/corpus-biomedico-portugues.

## Descrição

Este projeto coleta 32 artigos de revisão sistemática do domínio biomédico a partir do SciELO Brasil e SciELO Portugal, baixa seus metadados em formato XML, identifica referências bibliográficas em português, recupera os documentos completos, converte PDFs para TXT e realiza experimentos de similaridade utilizando TF-IDF e BM25.

Na versão atual do corpus foram processados 11 dos 32 artigos-semente, resultando em 118 documentos. Os textos completos não são redistribuídos, por direitos autorais.

## Scripts

`baixar2_xmls.py`
Baixa os metadados dos artigos em formato XML. Adiciona 3 tentativas por artigo e ignora arquivos já existentes, evitando downloads duplicados.

`analisar_referencias.py`
Analisa os XMLs e contabiliza as referências em português, inglês e outros idiomas. Gera `analise_referencias.xlsx`.

`extrair_referencias_pt.py`
Extrai as referências em português, recupera seus títulos e gera `referencias_pt.xlsx`.

`bm25.py`
Experimentos exploratórios de similaridade com TF-IDF e BM25, usando o texto completo dos artigos-semente como consulta.

`bm25_keywords.py`
Gera o ranking final do artigo: aplica o BM25 (BM25Okapi, parâmetros padrão) às palavras-chave de cada artigo-semente sobre os 118 documentos. Gera os dez primeiros de cada consulta em `ranking_bm25.csv`.

`calcular_metricas.py`
Calcula P@1 e R@1 por artigo-semente a partir de `dados/ranking.csv`. Gera `metricas_p1_r1.csv`.

## Dados (`dados/`)

`artigos_sementes.csv` (11 linhas): `seed_id`, `tema`, `titulo`, `ano`, `doi` do artigo-semente e `palavras_chave` (usadas como consulta).

`ranking.csv` (110 linhas): `seed_id`, `query`, `candidate_document`, `bm25_score`, `rank` (1 a 10) e `relevance` (julgamento manual: 1 relevante, -1 não relevante).

O identificador do documento tem a forma `semente.referência`: `1.56` é a referência 56 da lista de referências do artigo-semente 1 (o DOI está em `artigos_sementes.csv`). Atenção: `3.20` e `3.2` são documentos diferentes; leia a coluna como texto (`dtype={"candidate_document": str}`). Não abra e salve os arquivos no Excel em configuração regional brasileira: `1.56` vira `156` e os scores perdem o ponto decimal.

## Como reproduzir

1. Para cada artigo-semente, abra a lista de referências pelo DOI em `dados/artigos_sementes.csv` e localize os documentos pelo identificador de `dados/ranking.csv`.
2. Converta os PDFs para TXT e salve cada um como `<identificador>.txt` em `Referencias_txt/`.
3. Rode `bm25_keywords.py` para gerar o ranking e `calcular_metricas.py` para as métricas.

## Dependências

```
pip install requests openpyxl langdetect rank-bm25 nltk scikit-learn pandas numpy
```

## Fonte dos dados

* SciELO Brasil
* SciELO Portugal
* SciELO ArticleMeta API

## Licença dos dados

Consultas, rankings e julgamentos de relevância: CC BY 4.0. Os textos originais seguem as licenças de suas fontes.

