# NYC Taxi Data Analytics — Relatório da fase 01

[Início](../README.pt.md) | [English](analysis.en.md)

## Resumo executivo

**Contexto e objectivo.** Inspeccionar a amostra de táxis amarelos de Nova Iorque de 2017, avaliar a sua qualidade e identificar variáveis candidatas à futura previsão tarifária. A análise independente usou Python e Pandas para caracterizar 22.699 viagens e 18 colunas, verificar completude, sinalizar anomalias e derivar oito variáveis.

**Resultados.** Não foram encontrados valores nulos, linhas duplicadas nem falhas na conversão de datas. Há 321 registos únicos sinalizados (1,41%); os alertas não são erros confirmados. O total registado é $370.232,09; a tarifa média é $13,03 e a mediana $9,50. A correlação distância–tarifa é 0,757. Sete das 20 viagens mais longas coincidem com as 20 de maior valor total.

**Próximas etapas.** Confirmar causas das anomalias e representatividade; aprofundar a EDA; definir o momento e a variável-alvo da previsão; usar apenas variáveis disponíveis nesse momento; avaliar um modelo de referência em dados reservados. Nenhum modelo preditivo foi treinado nesta fase.

## Metodologia PACE

**Plan:** rever o dicionário, definir o objectivo de negócio e critérios reproduzíveis. **Analyze:** inspeccionar tipos, completude, distribuições, padrões temporais e alertas. **Construct:** não se aplica a esta etapa do curso; a modelação permanece planeada. **Execute:** comunicar resultados, limitações e próximos passos. Trata-se de documentação independente, não de um modelo do curso preenchido.

## Estrutura dos dados

22.699 registos; 8 colunas float64, 7 int64 e 3 object. Todas as colunas têm 22.699 valores não nulos. Os identificadores de origem são únicos. As datas foram convertidas para datetime sem falhas. As partidas abrangem 01/01/2017 a 31/12/2017. Os códigos e identificadores numéricos são categóricos, não medidas contínuas.

| Coluna | Tipo original | Descrição |
| --- | --- | --- |
| Unnamed: 0 | int64 | Identificador de origem |
| VendorID | int64 | Código do fornecedor tecnológico |
| tpep_pickup_datetime | object | Data/hora de início |
| tpep_dropoff_datetime | object | Data/hora de fim |
| passenger_count | int64 | Número de passageiros |
| trip_distance | float64 | Distância em milhas |
| RatecodeID | int64 | Código tarifário final |
| store_and_fwd_flag | object | Armazenado antes da transmissão (Y/N) |
| PULocationID | int64 | Zona de origem |
| DOLocationID | int64 | Zona de destino |
| payment_type | int64 | Código do método de pagamento |
| fare_amount | float64 | Tarifa do taxímetro em USD |
| extra | float64 | Encargos adicionais |
| mta_tax | float64 | Imposto MTA |
| tip_amount | float64 | Gorjeta registada em cartão |
| tolls_amount | float64 | Portagens |
| improvement_surcharge | float64 | Taxa de melhoria |
| total_amount | float64 | Total registado sem gorjetas em dinheiro |

## Estatísticas descritivas

| Variável | Média | Desvio-padrão | Min | Q1 | Mediana | Q3 | Max |
| --- | --- | --- | --- | --- | --- | --- | --- |
| trip_distance (mi) | 2,91 | 3,65 | 0,00 | 0,99 | 1,61 | 3,06 | 33,96 |
| fare_amount (USD) | 13,03 | 13,24 | -120,00 | 6,50 | 9,50 | 14,50 | 999,99 |
| total_amount (USD) | 16,31 | 16,10 | -120,30 | 8,75 | 11,80 | 17,80 | 1200,29 |
| duration_minutes | 17,01 | 62,00 | -16,98 | 6,65 | 11,18 | 18,38 | 1439,55 |
| passenger_count | 1,64 | 1,29 | 0,00 | 1,00 | 1,00 | 2,00 | 6,00 |

As médias de tarifa e duração superam as medianas; valores extremos influenciam as médias. A tarifa inclui valores negativos e um máximo de $999,99. O maior total é $1.200,29 numa viagem de 2,60 milhas. A maior distância é 33,96 milhas, com total de $150,30. O menor total é −$120,30. As tabelas completas das 20 viagens mais longas e dos 20 maiores/menores valores são geradas localmente pelo código, evitando redistribuir linhas da amostra.

## Auditoria da qualidade

| Critério de triagem | Registos |
| --- | --- |
| Distância zero | 148 |
| Duração >120 min | 48 |
| Diferença absoluta dos componentes >$0,011 | 43 |
| Zero passageiros | 33 |
| Duração não positiva | 27 |
| Velocidade >80 mph | 27 |
| Tarifa negativa | 14 |
| Total negativo | 14 |
| Tarifa >$100 | 13 |
| Tarifa zero | 6 |
| Código tarifário fora de 1–6 | 1 |

321 linhas únicas estão sinalizadas; 22.378 não apresentam estes alertas. Os critérios sobrepõem-se. Os limites (120 minutos, 80 mph, $100 e tolerância monetária de $0,011) são exploratórios e devem ser validados com especialistas. Valores negativos podem representar estornos; distâncias ou passageiros a zero podem ter explicações legítimas ou erros. Não eliminar registos apenas com estes critérios. Nenhuma linha original foi removida.

## Padrões temporais

| Mês | Viagens |
| --- | --- |
| 1 | 1997 |
| 2 | 1769 |
| 3 | 2049 |
| 4 | 2019 |
| 5 | 2013 |
| 6 | 1964 |
| 7 | 1697 |
| 8 | 1724 |
| 9 | 1734 |
| 10 | 2027 |
| 11 | 1843 |
| 12 | 1863 |

| Hora | Viagens |
| --- | --- |
| 00:00 | 737 |
| 01:00 | 525 |
| 02:00 | 386 |
| 03:00 | 287 |
| 04:00 | 235 |
| 05:00 | 235 |
| 06:00 | 499 |
| 07:00 | 857 |
| 08:00 | 1020 |
| 09:00 | 1112 |
| 10:00 | 1040 |
| 11:00 | 1088 |
| 12:00 | 1114 |
| 13:00 | 1127 |
| 14:00 | 1224 |
| 15:00 | 1167 |
| 16:00 | 1132 |
| 17:00 | 1216 |
| 18:00 | 1449 |
| 19:00 | 1454 |
| 20:00 | 1295 |
| 21:00 | 1281 |
| 22:00 | 1213 |
| 23:00 | 1006 |

Março tem a maior contagem mensal (2.049), Julho a menor (1.697). Às 19h regista-se o máximo (1.454); às 4h e 5h o mínimo (235). Os padrões referem-se à amostra.

## Pagamentos e fornecedores

| Pagamento | Viagens | Percentagem | Tarifa média USD | Gorjeta média USD |
| --- | --- | --- | --- | --- |
| 1 — Cartão | 15265 | 67,25% | 13,43 | 2,73 |
| 2 — Dinheiro | 7267 | 32,01% | 12,21 | 0,00 |
| 3 — Sem cobrança | 121 | 0,53% | 12,19 | 0,00 |
| 4 — Contestação | 46 | 0,20% | 9,91 | 0,00 |

| Fornecedor | Viagens | Percentagem | Total médio USD |
| --- | --- | --- | --- |
| 1 | 10073 | 44,38% | 16,30 |
| 2 | 12626 | 55,62% | 16,32 |

Fornecedor 1 = Creative Mobile Technologies; fornecedor 2 = VeriFone. Os totais médios registados são semelhantes. Gorjetas em dinheiro não são captadas; zero gorjetas registadas em dinheiro não significa ausência de gorjetas.

| Passageiros | Viagens cartão | Gorjeta média cartão USD | Todas viagens | Gorjeta média registada USD |
| --- | --- | --- | --- | --- |
| 0 | 27 | 2,61 | 33 | 2,14 |
| 1 | 10977 | 2,71 | 16117 | 1,85 |
| 2 | 2168 | 2,83 | 3305 | 1,86 |
| 3 | 600 | 2,73 | 953 | 1,72 |
| 4 | 267 | 2,61 | 455 | 1,53 |
| 5 | 775 | 2,76 | 1143 | 1,87 |
| 6 | 451 | 2,64 | 693 | 1,72 |

Dois passageiros apresentam a maior gorjeta média em cartão nesta amostra; não se afirma significância ou causalidade.

## Correlação

| | trip_distance | fare_amount | total_amount |
|---|---:|---:|---:|
| trip_distance | 1.000 | 0.757 | 0.767 |
| fare_amount | 0.757 | 1.000 | 0.987 |
| total_amount | 0.767 | 0.987 | 1.000 |

Correlação de Pearson sobre os registos originais, incluindo anomalias. O total incorpora a tarifa e não é um preditor legítimo desta. Distância e duração reais são medidas pós-viagem; um modelo antecipado precisa de estimativas disponíveis antes da partida.

## Variáveis derivadas

| Variável | Definição |
| --- | --- |
| duration_minutes | Fim menos início, em minutos |
| distance_km | Distância × 1,609344 |
| average_speed_mph | Distância dividida pela duração positiva em horas |
| fare_per_mile | Tarifa não negativa dividida pela distância positiva |
| pickup_hour | Hora de partida |
| pickup_month | Mês de partida |
| pickup_weekday | Dia da semana |
| is_weekend | Sábado ou domingo |

O indicador de revisão é um campo de controlo de qualidade separado das oito variáveis analíticas. Divisões por denominadores não positivos resultam intencionalmente em valores derivados ausentes. Excluir tarifa real e métricas derivadas da tarifa dos preditores de previsão tarifária.

## Reprodução e limitações

O conjunto integral de 2017 tem cerca de 113 milhões de viagens; a amostra do curso tem 22.699. A introdução da actividade indica outra contagem, mas o dicionário do laboratório e o CSV concordam em 22.699. A representatividade não foi estabelecida. Dados adicionais de trânsito, clima, geometria das zonas, eventos e rotas estimadas podem reforçar análises futuras. Não se afirma causalidade nem existência de modelo em produção.

Execute o código Python para gerar tabelas CSV detalhadas e cinco gráficos. O JSON agregado publicado é uma síntese das estatísticas verificadas independentemente. Documentos oficiais do curso e dados brutos não estão incluídos. Este portfólio foi desenvolvido com assistência de IA.

[Código Python](../src/analyze.py) · [Notebook](../notebooks/01_data_inspection.ipynb) · [JSON agregado](../results/summary.json)
