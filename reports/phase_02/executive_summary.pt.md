# Resumo executivo — Viagens de táxi em Nova Iorque (2017)
**Fase 02 · Análise exploratória · Portfólio independente**

## Objectivo
Compreender a amostra de 22.699 viagens, identificar possíveis problemas de qualidade, caracterizar as viagens e cobranças registadas e propor uma estratégia de tratamento de extremos baseada em evidências.

## Resultados principais
| Indicador | Resultado |
|---|---:|
| Viagens originais | 22.699 |
| Registos sinalizados pela triagem | 224 (0,99%) |
| Duração mediana | 11,18 min |
| Durações sinalizadas por IQR no original | 1.228 |
| Mês / trimestre com mais viagens | Março (2.049) / T2 (5.996) |
| Maior total mensal registado | Maio ($33.828,58) |
| Pearson distância–tarifa original / triagem | 0,757 / 0,943 |

![Dispersão agregada distância–tarifa; cada ponto representa uma classe de 0,5 milha com pelo menos cinco viagens](../../visualizations/phase_02/distance_fare_scatter.svg)

## Recomendação
Preservar os dados originais. Investigar medições e tarifas não positivas, número de passageiros e velocidades improváveis. Tratar o IQR como alerta, não como regra automática de eliminação. A triagem conserva 22.475 viagens; excluir todos os extremos IQR da duração nessa vista reduz a contagem para 21.262 e a tarifa média de $12,92 para $11,28. Comunicar separadamente cobranças líquidas originais e estimativas analíticas em triagem.

## Próximos passos e limitações
Validar as causas das excepções, integrar geometrias de zonas de táxi e desenvolver um modelo de referência sem fuga de informação. A amostra histórica não é um censo da cidade; as gorjetas em dinheiro não estão registadas e correlação não é desempenho preditivo. O scatter público é agregado (47 classes, 22.443 viagens; 32 suprimidas). CSV preparado para Tableau; workbook online ainda não publicado.

[Análise completa](analysis.pt.md) · [Guia Tableau](../../tableau/README.md) · [English](executive_summary.en.md)
