<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/banner-pt-BR-dark.svg">
  <img alt="pesquisas-eleitorais-2026: Retrato de 23 out 2026: mediana de 51,0%, 77% de chance pelo modelo para Flávio. A média das pesquisas subestimou a direita em 6 de 6 primeiros turnos." src="assets/brand/banner-pt-BR-light.svg" width="100%">
</picture>

**A média das pesquisas finais subestimou a direita no primeiro turno nas seis eleições de 2002 a 2022; no segundo turno desses anos o erro típico foi de 1,25 ponto e o maior, de 2,5, em 2002. A direção do erro variou entre as eleições. Em 23 de outubro de 2026, dois dias antes do segundo turno, a mediana das pesquisas dava a Flávio Bolsonaro 51,0% dos votos válidos, e o modelo, 77% de chance de vencer. Lula venceu com 51,79%. Das sete previsões registradas, uma acertou, uma acertou em parte e cinco erraram.**

[English](README.md) · **Português (Brasil)** · [Español](README.es.md) · [Italiano](README.it.md) · [עברית](README.he.md)

![código: GPL-3.0-or-later](https://img.shields.io/badge/code-GPL--3.0--or--later-0f766e)
![texto e figuras: CC BY 4.0](https://img.shields.io/badge/text-CC--BY--4.0-0f766e)
![Python 3.11+](https://img.shields.io/badge/python-3.11%2B-0f766e)
![testes: 10](https://img.shields.io/badge/tests-10_passing-0f766e)
![reprodutível: cadeia SHA-256](https://img.shields.io/badge/reproducible-SHA--256_chain-0f766e)
![pesquisas coletadas em 2026-10-23](https://img.shields.io/badge/polls%20collected-2026--10--23-c2410c)
[![OpenSSF Best Practices](https://www.bestpractices.dev/projects/18555/badge)](https://www.bestpractices.dev/projects/18555)

</div>

> [!IMPORTANT]
> **Achado.** Em 23 de outubro de 2026, dois dias antes do segundo turno, a mediana da pesquisa elegível mais recente coletada
> de cada um dos 17 institutos dava a Flávio Bolsonaro 51,0% dos votos válidos. Aplicando a essa mediana o
> erro histórico das médias das pesquisas finais nos seis segundos turnos presidenciais de 2002 a 2022 (1,25 pontos
> percentuais), o modelo lhe dava 77% de chance de vitória nas suposições centrais (de 55% a 79% entre os
> cenários do modelo central sem ajuste de viés): favorito, com muita incerteza. No primeiro turno, a média das pesquisas
> finais subestimou o candidato de direita nas seis eleições de 2002 a 2022; no segundo turno, o erro histórico médio foi de −0,30 pontos
> percentuais (erro-padrão 0,54, 4 de 6 eleições com sinal negativo), sem evidência conclusiva de viés
> direcional.

> [!WARNING]
> **Um retrato datado, não a leitura de hoje.** A previsão original para o segundo turno de 2026 reflete as pesquisas disponíveis em 23 de
> outubro de 2026. Este repositório foi criado nessa data, antes do voto, e a previsão original ficou sem mudança: o resultado e o veredito das
> sete previsões estão em [`PREREGISTRATION.md`](PREREGISTRATION.md). A análise histórica e a comparação
> entre institutos até 2022 não dependem dessa data.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/cards-pt-BR-dark.svg">
  <img alt="51,0% segundo turno: mediana de Flávio nos votos válidos, pesquisa mais recente de cada um dos 17 institutos; 77% chance de Flávio pelo modelo no cenário central; de 55% a 79% nos outros centros, sem ajuste de viés; 6/6 primeiros turnos, de 2002 a 2022, em que a média das pesquisas finais subestimou a direita; 1,25 pp erro típico (RMS) da média das pesquisas nos seis segundos turnos presidenciais, de 2002 a 2022" src="assets/brand/cards-pt-BR-light.svg" width="100%">
</picture>

Artigo, só em português: <https://ulissesflores.com/artigos/pesquisas-eleitorais-2026>. Versão técnica, também em português:
[`artigo/artigo-v1.md`](artigo/artigo-v1.md).

Este repositório guarda os dados e o código de um estudo sobre a acurácia das pesquisas presidenciais brasileiras, o lado para o qual elas erram e o que as pesquisas diziam antes do segundo turno de 2026: as pesquisas finais presidenciais de 1989 a 2026, 4.974 observações elegíveis de pesquisas de fim de campanha de presidente, governador e prefeito de 2012 a 2022 (primeiro turno até 21 dias e segundo turno até 14 dias antes do voto), as 38 rodadas do segundo turno de 2026 conferidas no registro do Tribunal Superior Eleitoral (TSE), o código que recalcula cada tabela e testes que conferem resultados publicados selecionados. O texto do estudo está em `artigo/`.

## O que este repositório acrescenta

1. **Uma base longa e aberta, com linhagens.** Pesquisas finais presidenciais de 1989 a 2026 e 4.974 observações elegíveis de pesquisas de fim de campanha de presidente, governador e prefeito de 2012 a 2022 (a base do Pindograma, refeita em código próprio: em 113 institutos casados, as contagens de pesquisas reconstruídas somam 72% das contagens publicadas, e os erros médios têm correlação 0,90). Ibope e Ipec, DataPoder360 e PoderData, Atlas Político e AtlasIntel entram como linhagens.
2. **Um teste de persistência.** Se a acurácia de cada instituto, em relação aos concorrentes na mesma disputa, se repete entre períodos. Repete pouco: a correlação de postos de Spearman do erro absoluto relativo da margem fica entre 0,06 e 0,38, e o último corte (2022) dá 0,06. O erro absoluto relativo por candidato persiste mais nos cortes anteriores (até 0,70) e chega a 0,20 no último.
3. **Conformidade verificável e previsões registradas.** Cada rodada de 2026 do agregado foi procurada no dado aberto de registro do TSE e comparada em cargo, data final do campo e número de entrevistas; contratante, margem e confiança são extraídos junto. Das 40 linhas, 34 batem com o registro e 6 diferem no número de entrevistas (5 dessas rodadas estão no agregado). Sete previsões estão em [`PREREGISTRATION.md`](PREREGISTRATION.md), datadas pelo primeiro commit do repositório (23 de outubro de 2026); não há carimbo de tempo externo, e esse arquivo fica fora do selo de integridade.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/chart-pt-BR-dark.svg">
  <img alt="Erro da média das pesquisas finais para o candidato de direita, por eleição (pontos percentuais): Primeiro turno 2002 −1,78; Primeiro turno 2006 −6,74; Primeiro turno 2010 −1,82; Primeiro turno 2014 −7,18; Primeiro turno 2018 −5,71; Primeiro turno 2022 −3,29; Segundo turno 2002 −2,50; Segundo turno 2006 −0,90; Segundo turno 2010 −0,41; Segundo turno 2014 1,08; Segundo turno 2018 0,97; Segundo turno 2022 −0,04" src="assets/brand/chart-pt-BR-light.svg" width="100%">
</picture>

## Veja como funciona

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/demo/verify-dark.gif">
  <img alt="Gravação de terminal: python3 -I make_provenance.py --verify recalcula o selo e mostra provenance verified com o hash da cadeia; python3 -I run_all.py reproduz os resultados, roda os dez testes e confere o selo de novo" src="assets/demo/verify-light.gif" width="760">
</picture>
</p>

## Em resumo

| | |
|---|---|
| Dados coletados | 23 de outubro de 2026 (pesquisas e o arquivo de registro do TSE daquele dia) e 23 de dezembro de 2026 (resultado oficial do segundo turno) |
| Segundo turno de 2026 | 38 rodadas de 17 institutos no agregado; 40 rodadas nos dados (ver Resultados) |
| História | pesquisas finais presidenciais de 1989 a 2022; 4.974 pesquisas elegíveis de fim de campanha de 2012 a 2022 |
| Cálculo | só a biblioteca padrão do Python (3.11+); o Pillow é opcional, para a imagem de capa |
| Selo | uma cadeia SHA-256 sobre código, testes, dados de entrada e resultados (números normalizados para seis casas decimais) |
| Testes | 10 testes selados que conferem resultados publicados selecionados (`tests/`); os testes do README (`tests_readme/`) ficam fora do selo |
| Licenças | código GPL-3.0-or-later; texto, tabelas e figuras CC-BY-4.0 |

## Início rápido

```bash
git clone https://github.com/ulissesflores/pesquisas-eleitorais-2026.git
cd pesquisas-eleitorais-2026
python3 -I run_all.py
python3 -m unittest discover -s tests_readme
```

Últimas linhas esperadas do terceiro comando, `python3 -I run_all.py` (o hash é o `chain_hash` de `output/provenance.json`):

```text
[ok] test_numeros_publicados.py::test_conformidade_tse
[ok] test_numeros_publicados.py::test_texto_do_site
[ok] test_numeros_publicados.py::test_determinismo
provenance verified: <chain_hash de output/provenance.json>
```

## Resultados

O segundo turno, como retrato de 23 de outubro de 2026 (antes do resultado):

| Pergunta | Resposta |
|---|---|
| Centro do segundo turno | 51,0% Flávio contra 49,0% Lula: mediana da pesquisa elegível mais recente coletada de cada um dos 17 institutos (a mediana de todas as 38 rodadas é 51,1%) |
| Chance de vitória de Flávio pelo modelo | 77%: o erro histórico das médias das pesquisas feitas nos sete dias anteriores ao voto (1,25 pontos) combinado com a incerteza de bootstrap da mediana (1,26 pontos no total), t de Student com 6 graus de liberdade, sem ajuste de viés; 69% só com os 8 institutos que têm 20 ou mais pesquisas finais de 2012 a 2022; 55% se a queda do início de outubro continuasse; de 92% a 62% para outras escalas de erro (0,7 a 3,3 pontos) |
| As pesquisas finais do primeiro turno de 2026 subestimaram Flávio? | Das 12 pesquisas finais, 11 permitem comparação direta, e as 11 o registraram abaixo da fatia oficial de votos válidos: 10 por mais de meio ponto, a Veritá por 0,03, dentro do arredondamento. A Palver publicou percentuais sobre o total de votos, não sobre os votos válidos. Erro médio do seu percentual entre os dois principais candidatos, nas 12: −1,89 ponto (−2,17 sem a Palver); do seu percentual de votos válidos, nas 11: −3,89 pontos. As mesmas 11 erraram Lula para os dois lados: 4 abaixo e 4 acima por mais de meio ponto, 3 com diferença de até meio ponto |
| O segundo turno repete o erro do primeiro? | Não nos dados históricos: correlação −0,61 entre os dois erros (n = 6) |
| A acurácia passada prevê a futura? | Pouco: Spearman de 0,06 a 0,38 no erro relativo da margem |
| Algum instituto erra sempre para o mesmo lado? | Padrões sugestivos, nenhum conclusivo; exploratório, em 12 institutos selecionados: em relação aos concorrentes, a Veritá pendeu ao PT em 0 de 5 ciclos eleitorais e a Paraná em 0 de 4 |

O erro da média das pesquisas finais para o candidato de direita, em votos válidos e pontos percentuais (negativo significa
subestimado; pesquisas até 7 dias antes do voto; o gráfico acima representa estas linhas):

| Eleição | Primeiro turno | Segundo turno |
|---|---:|---:|
| 2002 | −1,78 | −2,50 |
| 2006 | −6,74 | −0,90 |
| 2010 | −1,82 | −0,41 |
| 2014 | −7,18 | 1,08 |
| 2018 | −5,71 | 0,97 |
| 2022 | −3,29 | −0,04 |

Das 40 rodadas de `dados/rodadas_2t.csv`, 38 entram no agregado. Uma rodada da Alfa Inteligencia (registro BR-08496/2026) fica de fora porque a reportagem lhe atribui 2.700 entrevistas e o registro do TSE diz 1.200, e 2.700 é o tamanho da amostra de outro registro; uma rodada da CNT/MDA de 2 de outubro fica de fora porque seus percentuais não puderam ser confirmados na fonte. Pequenas diferenças de amostra entre reportagem e registro permanecem em 5 rodadas do agregado.

## O que é e o que não é afirmado

| Afirmado (e testado) | Não afirmado |
|---|---|
| Os números das tabelas, recalculáveis a partir de `dados/` | Que as previsões deram certo: cinco das sete erraram, e as pesquisas mais recentes dos 17 institutos disponíveis até 23 de outubro de 2026 superestimaram a fatia de Flávio nos votos válidos (classificação de dezembro em [`PREREGISTRATION.md`](PREREGISTRATION.md); resultados numéricos em `resultados/placar.json`, calculados por `codigo/placar.py`) |
| A calibração histórica do erro, a partir de seis segundos turnos presidenciais | Que 77% seja frequência de longo prazo: é uma conjectura implicada pelo modelo, a partir de seis eleições, construída sobre o erro de médias das pesquisas feitas nos sete dias anteriores ao voto e aplicada a uma mediana das pesquisas mais recentes, e é a leitura de 23 de outubro de 2026, não a de hoje |
| Nenhum padrão direcional conclusivo entre os 12 institutos testados por ciclo eleitoral | A ausência de viés em qualquer instituto: não rejeitar uma hipótese nula não a prova, e nem todo instituto foi testado |
| Os percentuais coletados em 23 de outubro de 2026 e o arquivo do TSE daquele dia são evidência congelada | Que as pesquisas possam ser coletadas de novo: reportagens mudam e o TSE regenera o arquivo todo dia (ver [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md)) |
| As previsões foram registradas no repositório em 23 de outubro de 2026 | Um carimbo de tempo externo dessa data: não existe, só as datas dos commits |

## Integridade

```bash
python3 -I make_provenance.py --verify
```

Uma cadeia SHA-256 sela o código, os testes, os dados de entrada declarados, os resultados (números normalizados para seis casas decimais) e a versão técnica do artigo. `PREREGISTRATION.md`, `make_provenance.py`, os arquivos README, as imagens de `assets/` e `tests_readme/` ficam fora do selo (a gravação da demonstração mostra o hash da cadeia, então não pode estar dentro dele). Detalhes e limites em [`REPRODUCIBILITY.md`](REPRODUCIBILITY.md).

## Estrutura

```text
codigo/        scripts (ordem em run_all.py)
dados/         rodadas e séries (URLs de fonte nas pesquisas coletadas); externo/ = cópias reduzidas do TSE (refeitas por codigo/reduz_tse.py) e Pindograma, sem alteração exceto uma coluna retirada; ambos diferem da fonte por privacidade (docs/privacy-removals.md)
resultados/    saídas JSON/CSV
artigo/        versão técnica (artigo-v1.md, montada de artigo-v1.src.md)
site/          fonte do artigo do site e material gerado (MDX, datasets dos gráficos, capa)
tests/         números publicados como asserções (selado)
tests_readme/  arte do README e README em cinco idiomas travados ao dado (fora do selo)
assets/        arte do README desenhada por código (brand/) e gravação de terminal (demo/)
docs/          adr/ (decisões), community/ (guias traduzidos), laudos/ (auditoria independente)
output/        selo de proveniência
```

## Como contribuir, segurança, licença

[CONTRIBUTING.md](CONTRIBUTING.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md) (relate
vulnerabilidades em privado) · guias traduzidos em [`docs/community/`](docs/community/) · código sob
[GPL-3.0-or-later](LICENSES/GPL-3.0.txt); texto, tabelas e figuras sob [CC BY 4.0](LICENSES/CC-BY-4.0.txt); dados de terceiros
mantêm as licenças de origem, veja o [`NOTICE`](NOTICE).

## Autor

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/brand/lab-lockup-dark.png">
  <img src="assets/brand/lab-lockup-light.png" width="300" alt="Codex Hash Research Laboratory">
</picture>

**Carlos Ulisses Flores**, Codex Hash Research Laboratory
[![ORCID](https://img.shields.io/badge/ORCID-0000--0002--6034--7765-a6ce39.svg)](https://orcid.org/0000-0002-6034-7765)
[![Site](https://img.shields.io/badge/web-ulissesflores.com-informational.svg)](https://ulissesflores.com)
[![Lattes](https://img.shields.io/badge/Lattes-6905246706890561-informational.svg)](http://lattes.cnpq.br/6905246706890561)

## Como citar

```bibtex
@software{flores_pesquisas_eleitorais_2026,
  author  = {Flores, Carlos Ulisses},
  title   = {Pesquisas eleitorais 2026: acurácia, direção do erro e cenários do 2º turno},
  year    = {2026},
  version = {0.2.0},
  url     = {https://github.com/ulissesflores/pesquisas-eleitorais-2026}
}
```

Esta versão não tem DOI. Metadados legíveis por máquina: [`CITATION.cff`](CITATION.cff) e [`codemeta.json`](codemeta.json).

## Referências fundamentais

- Mosteller, F., Hyman, H., McCarthy, P. J., Marks, E. S., & Truman, D. B. (1949). *The pre-election polls of 1948* (Bulletin 60). Social Science Research Council.
- Martin, E. A., Traugott, M. W., & Kennedy, C. (2005). A review and proposal for a new measure of poll accuracy. *Public Opinion Quarterly, 69*(3), 342-369. <https://doi.org/10.1093/poq/nfi044>
- Shirani-Mehr, H., Rothschild, D., Goel, S., & Gelman, A. (2018). Disentangling bias and variance in election polls. *Journal of the American Statistical Association, 113*(522), 607-614. <https://doi.org/10.1080/01621459.2018.1448823>
- Jennings, W., & Wlezien, C. (2018). Election polling errors across time and space. *Nature Human Behaviour, 2*(4), 276-283. <https://doi.org/10.1038/s41562-018-0315-6>
- Pindograma (2024). Ranking de institutos de pesquisa. <https://github.com/pindograma/ranking_de_institutos>

---

**Correção, 2026-12-23.** A tabela de resultados contava as 12 pesquisas finais do primeiro turno abaixo da fatia oficial de Flávio. Os percentuais da Palver são sobre o total de votos, não os válidos: só as outras 11 se comparam direto. O erro médio, −3,57 com as bases misturadas, agora é −3,89. A versão técnica selada, [`artigo/artigo-v1.md`](artigo/artigo-v1.md), mantém a contagem antiga.
