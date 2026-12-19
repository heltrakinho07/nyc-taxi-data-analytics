# Fase 02 — Análise exploratória de dados

[Início](../../README.pt.md) | [English](analysis.en.md)

## Resumo executivo

Objectivo: descrever padrões de viagens e cobranças, investigar registos extremos e comparar critérios alternativos de filtragem. Esta fase independente usa a mesma amostra de 22.699 registos de 2017 da fase 01; não representa a população integral da cidade. O SHA-256 do original coincide com a fase 01.

Resultados: Março lidera a contagem mensal (2.049), enquanto Maio apresenta o maior total mensal registado ($33.828,58). O segundo trimestre tem 5.996 viagens. Sexta-feira tem a maior contagem por dia da semana (3.413); as contagens não são normalizadas pelo número de ocorrências de cada dia da semana. A duração mediana é 11,18 minutos e a média 17,01 minutos, influenciada por registos longos. O IQR sinaliza 1.228 durações nos dados originais. Uma triagem analítica selecciona 22.475 viagens, excluindo 224 apenas dessa vista (0,99%). A correlação distância–tarifa é 0,757 no original e 0,943 na triagem. A mudança reflecte selecção e não demonstra melhoria preditiva.

Recomendação: preservar os dados brutos, conservar os alertas, validar medições suspeitas e eventos contabilísticos com o responsável pelos dados e usar vistas de sensibilidade. Não eliminar todos os outliers IQR; viagens longas podem ser legítimas. Utilizar os valores líquidos registados originais para reconciliação e uma amostra em triagem claramente identificada para exploração da relação distância–tarifa.

## Estratégia PACE (independente)

- **Plan:** Definir perguntas, fonte, unidades, acessibilidade e âmbito.
- **Analyze:** Converter datas, criar variáveis temporais, auditar anomalias físicas/monetárias e visualizar distribuições e procura.
- **Construct:** Construir vistas analíticas agregadas e visualizações; sem modelo preditivo nesta fase.
- **Execute:** Comunicar resultados, propor estratégia de outliers e preparar exportação para Tableau.

## Triagem de qualidade

A triagem é um critério de sensibilidade, não uma decisão definitiva de limpeza. Manter apenas distância, tarifa, duração e número de passageiros positivos, total registado não negativo, datas válidas, linhas não duplicadas, variáveis essenciais completas e velocidade estimada ≤80 mph. O limite de velocidade é ilustrativo. As contagens sobrepõem-se. Registos financeiros negativos ou nulos podem ser estornos, contestações ou viagens sem cobrança; permanecem nos totais financeiros originais.

| Alerta | Registos |
| --- | --- |
| invalid_timestamp | 0 |
| nonpositive_duration | 27 |
| nonpositive_distance | 148 |
| nonpositive_fare | 20 |
| negative_total | 14 |
| nonpositive_passengers | 33 |
| speed_over_80_mph | 27 |
| duplicate_row | 0 |
| missing_core | 0 |

A fase 01 sinalizou 321 registos com outro conjunto de regras de revisão. A fase 02 não invalida essa auditoria: esta triagem analítica responde deliberadamente a uma questão diferente.

## Outliers e sensibilidade

IQR = Q3 − Q1. Sinalizar valores estritamente fora de [Q1 − 1,5 × IQR, Q3 + 1,5 × IQR]. Calcular separadamente nos dados originais e em triagem; alertas IQR não confirmam erros de medição.

### Amostra original

| Variável | Q1 | Q3 | IQR | Inferior | Superior | Abaixo | Acima | Sinalizados |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| duration_minutes | 6,650 | 18,383 | 11,733 | -10,950 | 35,983 | 1 | 1227 | 1228 |
| trip_distance | 0,990 | 3,060 | 2,070 | -2,115 | 6,165 | 0 | 2527 | 2527 |
| fare_amount | 6,500 | 14,500 | 8,000 | -5,500 | 26,500 | 1 | 2063 | 2064 |
| total_amount | 8,750 | 17,800 | 9,050 | -4,825 | 31,375 | 5 | 2156 | 2161 |
| tip_amount | 0,000 | 2,450 | 2,450 | -3,675 | 6,125 | 0 | 1186 | 1186 |

### Amostra em triagem

| Variável | Q1 | Q3 | IQR | Inferior | Superior | Abaixo | Acima | Sinalizados |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| duration_minutes | 6,742 | 18,467 | 11,725 | -10,846 | 36,054 | 0 | 1213 | 1213 |
| trip_distance | 1,000 | 3,090 | 2,090 | -2,135 | 6,225 | 0 | 2481 | 2481 |
| fare_amount | 6,500 | 14,500 | 8,000 | -5,500 | 26,500 | 0 | 2011 | 2011 |
| total_amount | 8,750 | 17,800 | 9,050 | -4,825 | 31,375 | 0 | 2106 | 2106 |
| tip_amount | 0,000 | 2,450 | 2,450 | -3,675 | 6,125 | 0 | 1155 | 1155 |

| Conjunto | Viagens | Total registado USD | Duração média min | Duração mediana min | Tarifa média USD | Pearson distância–tarifa |
| --- | --- | --- | --- | --- | --- | --- |
| Original | 22.699 | 370.232,09 | 17,01 | 11,18 | 13,03 | 0,7566 |
| Com triagem | 22.475 | 363.771,62 | 17,09 | 11,25 | 12,92 | 0,9430 |
| Triagem, duração ≤120 min | 22.428 | 362.637,08 | 14,42 | 11,23 | 12,90 | 0,9430 |
| Triagem, duração dentro dos limites IQR | 21.262 | 301.335,75 | 12,50 | 10,72 | 11,28 | 0,9301 |

![Boxplots da duração](../../visualizations/phase_02/duration_boxplot.svg)

![Comparação de sensibilidade](../../visualizations/phase_02/sensitivity.svg)

O limite adicional de 120 minutos retira 47 viagens da vista em triagem; o filtro IQR da duração retira 1.213. Este último altera substancialmente as médias de tarifa e distância e pode censurar viagens longas legítimas. Privilegiar estatísticas originais e vistas de triagem; usar variantes de 120 minutos e IQR apenas para comparação, até validação.

## Distribuições e padrões temporais

![Histogramas](../../visualizations/phase_02/histograms.svg)

![Tendências mensais](../../visualizations/phase_02/monthly_trends.svg)

![Trimestre e dia da semana](../../visualizations/phase_02/quarter_weekday.svg)

As tabelas usam viagens e cobranças registadas originais, incluindo potenciais estornos; gorjetas em dinheiro não estão incluídas. São contagens amostrais, não taxas ajustadas pela exposição.

### Mês

| Mês | Viagens | Total registado USD | Tarifa média USD | Duração mediana min |
| --- | --- | --- | --- | --- |
| 1 | 1997 | 31.735,25 | 12,66 | 10,63 |
| 2 | 1769 | 28.937,89 | 13,01 | 11,02 |
| 3 | 2049 | 33.085,89 | 12,90 | 11,15 |
| 4 | 2019 | 32.012,54 | 12,65 | 10,87 |
| 5 | 2013 | 33.828,58 | 13,40 | 11,63 |
| 6 | 1964 | 32.920,52 | 13,47 | 11,65 |
| 7 | 1697 | 26.617,64 | 12,59 | 11,07 |
| 8 | 1724 | 27.759,56 | 12,93 | 10,98 |
| 9 | 1734 | 28.206,38 | 13,01 | 10,88 |
| 10 | 2027 | 33.065,83 | 12,97 | 11,35 |
| 11 | 1843 | 30.800,44 | 13,30 | 11,68 |
| 12 | 1863 | 31.261,57 | 13,41 | 11,30 |

### Trimestre

| Trimestre | Viagens | Total registado USD | Tarifa média USD | Duração mediana min |
| --- | --- | --- | --- | --- |
| 1 | 5815 | 93.759,03 | 12,85 | 10,90 |
| 2 | 5996 | 98.761,64 | 13,17 | 11,35 |
| 3 | 5155 | 82.583,58 | 12,84 | 10,98 |
| 4 | 5733 | 95.127,84 | 13,22 | 11,43 |

### Dia da semana

| Dia da semana | Viagens | Total registado USD | Tarifa média USD | Duração mediana min |
| --- | --- | --- | --- | --- |
| Monday | 2931 | 49.574,37 | 13,43 | 10,68 |
| Tuesday | 3198 | 52.527,14 | 13,05 | 11,32 |
| Wednesday | 3390 | 55.310,47 | 12,89 | 11,85 |
| Thursday | 3402 | 57.181,91 | 13,37 | 11,68 |
| Friday | 3413 | 55.818,74 | 12,98 | 11,63 |
| Saturday | 3367 | 51.195,40 | 12,35 | 10,65 |
| Sunday | 2998 | 48.624,06 | 13,18 | 10,18 |

### Hora

| Hora | Viagens | Total registado USD | Tarifa média USD | Duração mediana min |
| --- | --- | --- | --- | --- |
| 0 | 737 | 12.078,01 | 13,01 | 10,27 |
| 1 | 525 | 7.772,33 | 11,80 | 9,35 |
| 2 | 386 | 5.875,24 | 12,17 | 9,71 |
| 3 | 287 | 4.731,38 | 13,53 | 9,92 |
| 4 | 235 | 4.276,47 | 14,79 | 9,20 |
| 5 | 235 | 5.682,34 | 19,50 | 8,28 |
| 6 | 499 | 8.115,45 | 13,07 | 8,02 |
| 7 | 857 | 12.387,86 | 11,54 | 9,50 |
| 8 | 1020 | 15.668,48 | 12,36 | 10,86 |
| 9 | 1112 | 17.530,00 | 12,87 | 12,01 |
| 10 | 1040 | 16.206,10 | 12,73 | 11,10 |
| 11 | 1088 | 17.822,91 | 13,32 | 11,84 |
| 12 | 1114 | 17.573,18 | 12,95 | 11,77 |
| 13 | 1127 | 18.039,89 | 13,14 | 11,85 |
| 14 | 1224 | 20.393,67 | 13,65 | 11,92 |
| 15 | 1167 | 19.626,54 | 13,80 | 12,48 |
| 16 | 1132 | 19.674,33 | 13,63 | 12,03 |
| 17 | 1216 | 21.053,27 | 13,54 | 12,18 |
| 18 | 1449 | 24.907,02 | 13,28 | 12,15 |
| 19 | 1454 | 22.634,96 | 12,03 | 11,45 |
| 20 | 1295 | 20.346,32 | 12,31 | 10,40 |
| 21 | 1281 | 20.891,51 | 12,77 | 11,15 |
| 22 | 1213 | 19.958,93 | 12,92 | 11,02 |
| 23 | 1006 | 16.985,90 | 13,48 | 10,91 |


## Zonas de táxi

| ID top origem | Viagens | ID top destino | Viagens |
| --- | --- | --- | --- |
| 237 | 890 | 161 | 858 |
| 161 | 861 | 236 | 802 |
| 186 | 792 | 230 | 761 |
| 236 | 785 | 237 | 759 |
| 162 | 779 | 170 | 699 |
| 234 | 749 | 162 | 681 |
| 170 | 749 | 234 | 661 |
| 48 | 741 | 186 | 653 |
| 230 | 739 | 48 | 619 |
| 142 | 649 | 142 | 612 |

Os IDs de zona são categorias nominais. A cartografia de polígonos e nomes exige a tabela e geometrias oficiais das zonas, ainda não integradas.

## Tableau e relação distância–tarifa

![Diagrama de dispersão agregado](../../visualizations/phase_02/distance_fare_scatter.svg)

A dispersão pública utiliza classes de 0,5 milha com pelo menos cinco viagens da vista em triagem. Cada ponto representa distância e tarifa médias e o tamanho indica a contagem. 47 classes abrangem 22.443 das 22.475 viagens em triagem; 15 classes pequenas (32 viagens) são suprimidas deste gráfico/exportação públicos. Não são publicadas linhas individuais da fonte. O código também gera localmente um ficheiro por viagem para a dispersão detalhada no Tableau; manter local salvo autorização explícita de redistribuição.

Utilizar o [guia Tableau](../../tableau/README.md) e o [CSV agregado](../../tableau/scatter_bins.csv). Nenhum workbook foi publicado no Tableau Public.

## Reprodução e limitações

Executar src/eda.py com a amostra autorizada; consultar o notebook e os testes. Correlação é descritiva, não causal nem desempenho preditivo. Duração e distância reais só se conhecem depois da viagem. Um modelo futuro deve evitar total cobrado ou variáveis derivadas da tarifa para prever a tarifa. Nenhum dado foi sobrescrito e nenhum template oficial ou resposta submetida ao curso é distribuído. Esta fase foi produzida com assistência de IA.

[Notebook](../../notebooks/02_exploratory_data_analysis.ipynb) · [Python](../../src/eda.py) · [JSON](../../results/phase_02/summary.json)
