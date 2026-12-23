# Previsões registradas antes do 2º turno de 25/10/2026

Registradas em 23/10/2026, antes das rodadas finais de 24/10 e do resultado. O selo deste registro é o
`chain_hash` de `output/provenance.json` na versão 0.1.0; emendas entram abaixo, datadas, nunca reescritas.

**Esclarecimento, 23/12/2026.** O selo citado na abertura cobre a versão técnica do artigo, que traz as sete previsões. Este
arquivo ficou fora dele. A data deste arquivo depende do histórico de commits; não há carimbo de tempo externo.

| # | Previsão | Regra de decisão |
| --- | --- | --- |
| P1 | Flávio vence com probabilidade 0,77 | escore de Brier: 0,052 se Flávio vencer, 0,595 se perder |
| P2 | Fatia de Flávio nos válidos entre 49,2% e 52,8% (80%) e entre 47,9% e 54,1% (95%) | resultado oficial do TSE |
| P3 | O erro absoluto da mediana das pesquisas será menor que 1,25 pp | resultado oficial do TSE |
| P4 | A mediana dos 8 institutos com 20+ pesquisas finais (50,66) erra menos que a dos demais (51,02) | erro absoluto de cada mediana |
| P5 | Correlação de postos entre o erro na margem de cada instituto no 1º e no 2º turno de 2026 entre -0,2 e 0,4 | erro M5 de cada instituto com rodada nos dois turnos |
| P6 | Erro bipartidário do agregado no 2º turno menor que 1,9 pp em módulo (o tamanho do erro do 1º turno) | resultado oficial do TSE |
| P7 | Gerp (+1,93) e Vox Brasil (-1,65), os dois maiores efeitos de casa de 2026, ficam ambos mais longe do resultado que a mediana | erro absoluto de cada um |

Fora do registro, de propósito: as rodadas de 24/10 entram só como atualização datada e não alteram P1 a P7.

## Emendas

(nenhuma)

## Veredito

Preenchido em 23/12/2026. As linhas P1 a P7 acima são as de 23/10/2026, sem emenda.

O selo de 23/10/2026 (commit `ae28c6b`) é `15194321210777f011d47eaee0037f4befd8d1d3c6faf1e77bc3088c2c0f5bb4`. A versão
técnica, `artigo/artigo-v1.md`, não mudou desde então; as sete previsões estão na seção 7.

Resultado oficial: Lula 64.256.232 votos (51,79% dos válidos), Flávio 59.826.041 (48,21%), 100% das seções
totalizadas. Fonte: arquivo do TSE gerado em 25/10/2026, 23:27:02, baixado em 23/12/2026, 02:24 (GMT-3) de
<https://resultados.tse.jus.br/oficial/ele2026/6258/dados/br/br-c0001-e006258-u.json>.
Os campos usados e o hash do original estão em `dados/resultado_2t_2026.json`; a conta, em `codigo/placar.py`; a saída, em
`resultados/placar.json`.

A classificação abaixo é de dezembro. P1 conta como erro porque o candidato apontado como favorito perdeu, e P2 como acerto
parcial porque o resultado caiu em apenas uma das duas faixas. O registro de outubro previa o escore de P1 e a conferência das
duas faixas de P2.

| # | O que aconteceu | Veredito |
| --- | --- | --- |
| P1 | Flávio perdeu; escore de Brier 0,595 com a probabilidade sem arredondar, 0,7712 (0,593 com 0,77); dar 50% a cada candidato faria 0,25 | errou |
| P2 | 48,21%: fora do intervalo de 80%, dentro do de 95% | acertou em parte (fora da faixa de 80%, dentro da de 95%) |
| P3 | A mediana (51,00) errou 2,79 pp | errou |
| P4 | Erro de 2,45 pp nos 8 institutos com 20+ pesquisas e de 2,81 pp nos demais | acertou |
| P5 | Correlação de postos de 0,46 entre os erros com sinal de 12 institutos (posto médio nos empates) | errou |
| P6 | A mediana das 17 rodadas errou 2,79 pp, a favor de Flávio; a regra é em módulo | errou |
| P7 | Gerp errou 4,42 pp; Vox Brasil, 1,17 pp, o menor erro dos 17 | errou |

As 17 rodadas usadas, a mais recente de cada instituto, deram a Flávio mais do que as urnas. O modelo central dava 3,5% de chance a um resultado de 48,21%
ou menos. A média das 15 rodadas com campo até 7 dias antes errou 2,79 pp, o maior erro de 2º turno da série desde 2002; com
2026, o erro típico (RMS) passa de 1,25 para 1,57 pp, com os erros históricos sem arredondar
(`resultados/probabilidade.json`, campo `erro_agregado_2T_por_ano`). As rodadas de 24/10 não entram, como registrado.
