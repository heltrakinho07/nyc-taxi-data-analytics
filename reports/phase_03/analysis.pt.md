# Fase 03 — Inferência estatística

**Questão.** As tarifas médias medidas pelo taxímetro diferem entre viagens pagas por cartão e em dinheiro na amostra de 2017? A descrição do laboratório refere 408.294 linhas, mas o CSV fornecido possui 22.699 e é idêntico ao da Fase 02 (SHA-256).

**Método.** H0: as médias populacionais são iguais; H1: diferem. Teste t bilateral de Welch, nível de significância de 5%, sem assumir variâncias iguais. Excluímos 167 viagens com outros métodos de pagamento. A comparação principal conserva valores anómalos finitos; a sensibilidade utiliza a triagem da Fase 02 e a tarifa padrão. Apresentamos a diferença em USD, IC de 95% e g de Hedges com desvio-padrão combinado.

| Cenário | n cartão | n dinheiro | Média cartão | Média dinheiro | Diferença | IC 95% | Valor-p |
|---|---:|---:|---:|---:|---:|---:|---:|
| Original | 15.265 | 7.267 | 13,43 | 12,21 | 1,22 | [0,87; 1,56] | 6,80e-12 |
| Triagem | 15.163 | 7.195 | 13,25 | 12,18 | 1,07 | [0,77; 1,37] | 1,76e-12 |
| Triagem, tarifa padrão | 14.768 | 7.037 | 12,14 | 11,23 | 0,91 | [0,68; 1,14] | 1,86e-14 |

**Interpretação.** t=6,867; g de Hedges=0,092 no original. A diferença é detectável estatisticamente, mas pequena em relação à variabilidade dentro dos grupos. As escolhas de pagamento não foram aleatorizadas: não se trata de um teste A/B experimental. Distância, tempo, classe tarifária, localização e comportamento podem confundir a associação. Não é possível avaliar agrupamentos de viagens repetidas com os identificadores disponíveis. O filtro de tarifa padrão não ajusta todos os factores de confundimento. A validade do IC depende da independência assumida e a representatividade não está demonstrada.

**Recomendação.** Não utilizar o resultado como evidência causal para incentivar pagamentos por cartão visando elevar tarifas. Investigar os factores de confundimento e usar desenho aleatorizado ou quase-experimental adequado para inferência causal. Conservar registos extremos de forma auditável.
