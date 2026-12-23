# A virada do segundo turno de 2026: como refazer as contas

Contas do artigo https://ulissesflores.com/artigos/virada-segundo-turno-2026 .

## O que cada roteiro faz

| Afirmação do artigo | Roteiro | Saída |
| --- | --- | --- |
| 111 segundos turnos, 29 viradas, 12 de 23 até 3 pontos, 20 de 111 na fatia, 73,6% | `virada_historica.py` | `resultados/virada_historica.json` |
| Um terço dos eleitores de Caiado e perto de 40% dos de Renan Santos | `virada_origem_base.py`, `virada_origem.py` | `resultados/virada_origem.tsv` |
| Nenhuma seção com mais votos que eleitores; ganho quase igual nos quatro modelos de urna | `virada_secoes.py`, `virada_testes_secao.py` | `resultados/virada_testes_secao.txt` |
| R$ 13,0 e R$ 15,1 bilhões; Lula não cresceu mais onde há mais beneficiários | `virada_beneficios.py` | `resultados/virada_beneficios.txt` |
| Lula cresceu um pouco mais onde o valor subiu mais, em algumas formas de fazer a conta | `virada_reajuste.py` | `resultados/virada_reajuste.txt` |

`virada_historica.py` usa só a biblioteca padrão e lê um arquivo que já está aqui. Os outros pedem `requirements-virada.txt` e os arquivos da lista abaixo.

```bash
python3 -I codigo/virada_historica.py
python3 -I tests/test_virada.py
```

```bash
pip install -r requirements-virada.txt   # Python 3.12 ou mais novo
python3 codigo/virada_secoes.py
for r in testes_secao comparecimento beneficios reajuste origem_primeira; do python3 codigo/virada_$r.py > resultados/virada_$r.txt; done
python3 codigo/virada_origem_base.py
python3 codigo/virada_origem.py
python3 codigo/virada_origem.py --tamanho-constante
```

A tabela `dados/historico_segundos_turnos.csv` se refaz com os nove arquivos do TSE do fim da lista:

```bash
python3 codigo/historico_tse_extrai.py
python3 codigo/historico_tse_corrige_1998.py
```

## A conta da origem dos votos mudou depois de ver os dados

O plano (`plano-virada-secoes.md`) previa uma regressão por estado, com cada taxa entre 0 e 1. Ela foi feita: é `virada_origem_primeira.py`. Deu a Lula 45% dos eleitores de Caiado e 50% dos de Renan Santos.

Essa conta tem um defeito: não obriga as taxas de cada candidato a somar 100%, nem inclui quem deixou de votar. As de Caiado somam 113%.

A segunda conta, `virada_origem.py`, corrige os dois pontos e fecha os totais de cada estado. Deu 33% para Caiado e 39% para Renan Santos. É a que o artigo usa. **Ela foi escrita depois de ver os dados e o resultado da primeira**; por isso as duas estão aqui.

Usando só as seções que não mudaram de tamanho entre os turnos, a segunda conta dá 34% e 41% (`--tamanho-constante`).

As duas supõem que os eleitores de um candidato se dividem do mesmo jeito em todas as seções de um estado. O voto é secreto, e nenhuma das duas é contagem.

## Outras diferenças entre plano e artigo

- `plano-virada-historica.md` põe como corte principal as vantagens de até 5 pontos: 15 viradas em 34. O artigo cita até 3 pontos: 12 em 23. O JSON traz os dois.
- O teste do reajuste por família não estava em plano nenhum: surgiu no meio da análise. O resultado muda com os controles, e em parte das formas não se distingue de zero. O artigo não dá número por isso.
- O ganho por modelo de urna também não estava no plano: é exploratório.
- Previsto em `plano-virada-secoes.md` e não feito: comparar com 2022 e 2018 as seções onde o adversário de Lula perdeu votos; horário de voto por seção; excesso de percentuais redondos; salto entre seções do mesmo local; comparecimento contra fatia do vencedor no 1º turno. Previsto em `plano-virada-historica.md` e não feito: a comparação só com eliminados próximos do líder.
- O artigo não cita os testes de comparecimento, que estão em `virada_comparecimento.py`. A comparação com 2022 estava prevista, mas foi feita depois de ver o resultado de 2026. A seção abaixo mostra os resultados.
- O plano das seções cita 34.330 votos depois das 17h, número da imprensa em 26/10. O artigo usa 34.393, do TSE. O `NOTAS.md` que o plano menciona é um arquivo de trabalho e não está aqui.

## Comparecimento contra voto

Comparecimento e votos do vencedor subindo juntos são um dos sinais que se procuram em urna enchida. Eleitor novo que vota no vencedor dá o mesmo desenho, então o sinal sozinho não prova nada. As contas usam as seções com 50 eleitores ou mais.

**Teste previsto: nível.** Fatia de Lula nos votos válidos do 2º turno contra o comparecimento da seção.

| Pontos a mais de Lula por ponto de comparecimento | 2022 | 2026 |
| --- | --- | --- |
| No país | -0,243 | +0,138 |
| Entre seções da mesma zona e do mesmo município | -0,141 | -0,121 |

No país o sinal mudou de um ano para o outro, com correlação perto de zero nos dois (-0,09 e +0,05). Dentro das zonas, Lula vai um pouco pior onde o comparecimento é maior, nos dois anos: o contrário do sinal procurado.

**Variante: mudança entre os turnos.** Em 2026, a diferença a favor de Lula cresceu 3,5 pontos dos eleitores no décimo das seções que mais perdeu comparecimento e 5,5 no décimo que mais ganhou.

| Pontos a mais na diferença por ponto a mais de comparecimento | 2022 | 2026 |
| --- | --- | --- |
| No país | 0,057 | 0,171 |
| Entre seções da mesma zona e do mesmo município | 0,161 | 0,161 |
| Entre seções da mesma zona, juntando os municípios | 0,155 | 0,172 |
| Mesma zona e município, só seções que não mudaram de tamanho | 0,186 | 0,169 |

No país a relação foi mais forte em 2026. Dentro das zonas ela é parecida nos dois anos, e a ordem entre eles depende do recorte. Lula e o adversário crescem com o comparecimento nos dois anos.

Seções com comparecimento de 99% ou mais: 3 em 471.855 em 2022 e 19 em 498.950 em 2026.

Seções em que um candidato teve 99% ou mais dos válidos no 2º turno: em 2022, 242 para Lula e 1 para Bolsonaro; em 2026, 186 para Lula e 6 para Flávio (`virada_testes_secao.txt`, só seções com 50 votos válidos ou mais).

Dentro das zonas, o desenho não é próprio de 2026. Por que a relação no país mudou de 2022 para 2026 fica sem explicação aqui. Nada disso atesta a urna.

## Arquivos de entrada

Vão na pasta `brutos/`, que não é versionada. Todos são públicos.

| Arquivo em `brutos/` | Origem | SHA-256 da cópia usada |
| --- | --- | --- |
| votacao_secao_2026_BR.zip | https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_secao/votacao_secao_2026_BR.zip | c928321f63f2d095706fca73d4607c048d2ada23bda6876455d6911aaf1bc9c1 |
| votacao_secao_2022_BR.zip | https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_secao/votacao_secao_2022_BR.zip | 9353993de5cf03778aef44e01d4925e7ee105f5262491d344a2f0dbc956b0139 |
| detalhe_votacao_secao_2026.zip | https://cdn.tse.jus.br/estatistica/sead/odsele/detalhe_votacao_secao/detalhe_votacao_secao_2026.zip | 8ef9ce3a85cde260471faf7a83a9b4f5ccf3993fdda942aacaa658574344789c |
| detalhe_votacao_secao_2022.zip | https://cdn.tse.jus.br/estatistica/sead/odsele/detalhe_votacao_secao/detalhe_votacao_secao_2022.zip | ad22c50b9e6d9dfb096a2170680a190f1734895ba89d8977b95fd63ca02c03da |
| ibge_municipios.json | https://servicodados.ibge.gov.br/api/v1/localidades/municipios?view=nivelado | 28df854e73f8664a78049fed4bd0ca281047cb69dff73ae7e3660812938feb98 |
| mds_202609.json | https://aplicacoes.mds.gov.br/sagi/servicos/misocial?q=*:*&fq=anomes_s:202609&rows=6000&wt=json | 7cad975edef2ed134bef0d7c201db13bca138bb379375dea84c4b7d04ab00a48 |
| mds_202610.json | o mesmo endereço, com 202610 | c2852e6b45b3dceba290fc113fefc5401ced27402c0e9310e74061411c3bc552 |
| 1994.zip, só para a extração histórica | https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_1994.zip | 67e6525a84aedbd6a27b6bc525642d7d904011f6f02caf5ac56e60a4cc384913 |
| 1998.zip, só para a extração histórica | https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_1998.zip | 8cb16d1c4901efdb46334df5f534712c1d36eea379725d68e33b9f3534963ab4 |
| 2002.zip, só para a extração histórica | https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_2002.zip | c1b7eabc9415ad853e10b11958c3e22ad6f248afbc6acb6a0cab38f4b25635ee |
| 2006.zip, só para a extração histórica | https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_2006.zip | 9bd23c339924ee761347a80590deff8bbbe2f483ff5a5b3d478998ce59ec929e |
| 2010.zip, só para a extração histórica | https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_2010.zip | fc7052974632351a3dc81e8ec17312889687eae0b2d56508259f91deecadd563 |
| 2014.zip, só para a extração histórica | https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_2014.zip | f41bceb427820c068b2b14b87befa69d8c333638644eea0e8337534f9b349fd3 |
| 2018.zip, só para a extração histórica | https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_2018.zip | f880848ef4ba340b15cb91ff0754aa370d34ca7b7e605d6607c0f2a75009adc8 |
| 2022.zip, só para a extração histórica | https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_2022.zip | 9483db0dc328f6f663c2a33607801f7f2904bc338eb9868b99fa2529c80de362 |
| 2026.zip, só para a extração histórica | https://cdn.tse.jus.br/estatistica/sead/odsele/votacao_candidato_munzona/votacao_candidato_munzona_2026.zip | e19ade23b9aff1a28b62155041e4afa6441fe5b7f6cc0e6506729a4cf5a89909 |

Os nove arquivos da extração histórica foram baixados de novo em 23/12/2026, e a tabela `dados/historico_segundos_turnos.csv` foi refeita a partir deles. O TSE atualiza o arquivo de 2026: o daquele dia trazia "NÃO ELEITO" no lugar de "2º TURNO" em 12 linhas de governador. Nenhum voto mudou, e a conta das viradas é a mesma. Se o SHA-256 de 2026 for outro, compare os votos.

Os arquivos do ministério trazem junto o tempo que a consulta levou, e por isso o SHA-256 pode mudar a cada vez; compare os totais.
