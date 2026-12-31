# Resumo executivo — Regressão de tarifas de táxi

**Objectivo.** Estimar tarifas de viagens com informação disponível antes da partida, utilizando a amostra de 22.699 viagens de 2017.

**Método.** Regressão linear múltipla com distância e duração médias históricas da rota, número de passageiros, hora de ponta e fornecedor. O modelo exploratório calcula as médias com toda a amostra; a avaliação rigorosa calcula as variáveis históricas de treino fora da respectiva dobra e utiliza apenas o histórico de treino no teste. A padronização é ajustada exclusivamente no treino.

| Avaliação | R² | MAE (USD) | RMSE (USD) |
|---|---:|---:|---:|
| Referência exploratória (tarifa limitada) | 0,8683 | 2,13 | 3,79 |
| Sem fuga de informação (tarifa limitada) | 0,6602 | 3,45 | 6,08 |
| Sem fuga de informação (tarifa original) | 0,6256 | 3,51 | 6,64 |

**Recomendação.** Usar a avaliação rigorosa para analisar a viabilidade real. Cerca de 8,59% das viagens de teste apresentam rotas ausentes do treino. Validar regimes tarifários especiais, intervalos temporais e geográficos independentes, variância dos resíduos, multicolinearidade e intervalos de previsão. O modelo é exploratório e não está em produção.

Fonte: amostra NYC TLC Yellow Taxi 2017 fornecida pelo estudante. Portfólio independente com assistência de IA.
