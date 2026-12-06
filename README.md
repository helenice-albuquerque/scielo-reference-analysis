# Corpus Biomédico em Português — SciELO

Coleta e organização de revisões sistemáticas biomédicas em português para construção de um corpus destinado a experimentos de Recuperação de Informação e modelos de linguagem.

Artigo: Um Corpus Biomédico em Português para Recuperação de Informação (Linguamática). Dataset (consultas, ranking e julgamentos de relevância): https://huggingface.co/datasets/Helenice/corpus-biomedico-portugues.

## Descrição

Este projeto coleta 32 artigos de revisão sistemática do domínio biomédico a partir do SciELO Brasil e SciELO Portugal, baixa seus metadados em formato XML, identifica referências bibliográficas em português, recupera os documentos completos, converte PDFs para TXT e realiza experimentos de similaridade utilizando TF-IDF e BM25.

Na versão atual do corpus foram processados 11 dos 32 artigos-semente, resultando em 118 documentos. Os textos completos não são redistribuídos, por direitos autorais.

## Scripts

### `baixar2_xmls.py`
Baixa os metadados dos artigos em formato XML. Adiciona 3 tentativas por artigo e ignora arquivos já existentes, evitando downloads duplicados.

### `analisar_referencias.py`
Analisa os XMLs e contabiliza as referências em português, inglês e outros idiomas. Gera `analise_referencias.xlsx`.

### `extrair_referencias_pt.py`
Extrai as referências em português, recupera seus títulos e gera `referencias_pt.xlsx`.

### `bm25.py`
Experimentos exploratórios de similaridade com TF-IDF e BM25, usando o texto completo dos artigos-semente como consulta.

## Dependências

```bash
pip install requests openpyxl langdetect rank-bm25 nltk scikit-learn pandas numpy
```

## Fonte dos dados

- SciELO Brasil
- SciELO Portugal
- SciELO ArticleMeta API

