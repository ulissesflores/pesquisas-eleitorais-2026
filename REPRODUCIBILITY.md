# Reprodutibilidade

## O que se refaz e o que está congelado

1. **Derivação reproduzível.** Tudo em `resultados/`, menos as saídas do item 3, `artigo/artigo-v1.md` e `site/material/` é recalculado por
   `python3 -I run_all.py` a partir de `dados/` e `codigo/`, só com a biblioteca padrão do Python 3.11+. O
   `chain_hash` de `output/provenance.json` sela código, testes, dados declarados e resultados; `run_all.py` termina
   com `python3 -I make_provenance.py --verify`, que recalcula o selo e reprova qualquer divergência. Código e dados
   de entrada entram no selo byte a byte; os resultados numéricos entram arredondados a 6 casas decimais, porque a
   biblioteca matemática de cada sistema operacional difere na última casa binária (medido: macOS x Linux do CI).
2. **Evidência congelada, não re-rodável.** A coleta dos percentuais de cada pesquisa (reportagens e relatórios de
   institutos lidos em 23/10/2026) e o arquivo de registro do TSE daquele dia não podem ser refeitos: o TSE regenera
   o arquivo diariamente e reportagens mudam. Por isso a cópia reduzida do arquivo do TSE (sem dado pessoal, `docs/privacy-removals.md`) fica em `dados/externo/tse/` e cada
   linha de `dados/*.csv` coletada à mão traz a URL de onde o número saiu.
3. **Saídas congeladas, re-rodáveis com download.** `resultados/virada_*.tsv` e `resultados/virada_*.txt` saem de roteiros que
   pedem Python 3.12, `requirements-virada.txt` e arquivos grandes do TSE. `run_all.py` não os roda; o selo cobre as saídas byte a byte.
   `dados/historico_segundos_turnos.csv` também vem do TSE e se refaz do mesmo jeito.

## Trilha 1, leve (segundos)

```bash
python3 -I run_all.py
```

Saída esperada nas últimas linhas: `[ok] test_virada.py::test_comparecimento` e
`provenance verified: <chain_hash>`.

## Trilha 2, conferência de fora

- Registro das pesquisas: baixe `pesquisa_eleitoral_2026.zip` e `pesquisa_contratante_2026.zip` em https://dadosabertos.tse.jus.br (pacote `pesquisas-eleitorais-2026`) e rode `python3 -I codigo/reduz_tse.py --eleitoral <zip> --contratante <zip>`: o script imprime o sha256 de cada zip e diz se é a cópia de 23/10/2026 (`c16b230b…1014` e `66909ed6…b090`); com essa cópia, os dois CSV reduzidos saem idênticos aos versionados. Depois rode `codigo/confere_tse.py`; registros e datas de 23/10 devem bater, ainda que o arquivo novo tenha mais registros.
- Base 2012-2022: clone https://github.com/pindograma/ranking_de_institutos e compare `data/` com
  `dados/externo/pindograma_ranking_de_institutos/data/`. Há uma diferença esperada: a cópia não tem a coluna `hirer` de
  `polls/late_polls_2012_2014_2016_2018.csv` (`docs/privacy-removals.md` diz como conferir).

- Virada do segundo turno: `docs/virada.md` traz os endereços, os SHA-256 e os comandos. Refeita em 23/12/2026 por esses comandos.

## O que não pode ser re-rodado

- Os percentuais das rodadas de 2026 e das pesquisas finais de 1989-2022 (coleta manual, com URL por linha).
- A capa (`site/material/hero.png`) depende da versão do Pillow e fica fora do selo.

## Limites declarados

A replicação da base do Pindograma reproduz o erro médio por instituto do ranking publicado com correlação de 0,90,
mas cobre cerca de 72% das pesquisas dele; a diferença não foi diagnosticada. As demais ameaças à validade estão na
seção 6 de `artigo/artigo-v1.md`.
