# NYC Taxi Data Analytics

[English](README.md) | **Português**

Portfólio independente de aprendizagem, desenvolvido com assistência de IA e inspirado no certificado Google Advanced Data Analytics (Foundations of Data Science). Investiga uma amostra de viagens de táxi amarelo de Nova Iorque de 2017 e prepara os dados para futura previsão de tarifas. Não é uma solução oficial do curso nem um modelo em produção.

## Fase 01 — Inspecção e preparação de dados

| Indicador | Resultado |
|---|---:|
| Viagens | 22.699 |
| Variáveis originais | 18 |
| Células nulas / linhas duplicadas | 0 / 0 |
| Registos únicos sinalizados | 321 (1,41%) |
| Novas variáveis | 8 |
| Total de cobranças registadas | $370.232,09 |
| Tarifa média / mediana | $13,03 / $9,50 |
| Distância média | 2,91 mi |
| Duração mediana | 11,18 min |
| Correlação distância–tarifa | 0,757 |

## Documentação

- [Resultados e metodologia em português](reports/analysis.pt.md) · [EN](reports/analysis.en.md)
- [Notebook bilingue](notebooks/01_data_inspection.ipynb)
- [Código Python reproduzível](src/analyze.py)
- [Origem dos dados e configuração](data/README.md)
- [Resultados agregados](results/summary.json)

- [Gráficos e visualizações bilingues](visualizations/README.md)

## Reprodução

```bash
git clone https://github.com/heltrakinho07/nyc-taxi-data-analytics.git
cd nyc-taxi-data-analytics
python -m venv .venv
# Active o ambiente virtual
python -m pip install -r requirements.txt
# Coloque a amostra autorizada em data/2017_Yellow_Taxi_Trip_Data.csv
python src/analyze.py data/2017_Yellow_Taxi_Trip_Data.csv
jupyter notebook notebooks/01_data_inspection.ipynb
```

O código preserva os dados originais e gera tabelas, contagens de alertas, gráficos e JSON em `outputs/`. O CSV e os modelos oficiais do curso não são redistribuídos.

## Fase 02 — Análise exploratória e visualização

Análise executada sobre a amostra original: 22.475 viagens na vista em triagem, 224 sinalizadas (0,99%) e 1.228 durações sinalizadas pelo IQR nos dados originais. Os valores extremos não foram eliminados da fonte.

- [Relatório EDA (PT)](reports/phase_02/analysis.pt.md) · [EN](reports/phase_02/analysis.en.md)
- [Resumo executivo (PT)](reports/phase_02/executive_summary.pt.md) · [EN](reports/phase_02/executive_summary.en.md)
- [Notebook bilingue executado](notebooks/02_exploratory_data_analysis.ipynb) · [Código](src/eda.py) · [Resultados JSON](results/phase_02/summary.json)
- [Galeria de seis gráficos](visualizations/phase_02/README.md)
- [Tableau: CSV agregado e guia](tableau/README.md) — workbook no Tableau Public ainda por publicar.

```bash
python src/eda.py data/2017_Yellow_Taxi_Trip_Data.csv
jupyter notebook notebooks/02_exploratory_data_analysis.ipynb
```

## Roteiro

- [x] Inspecção, auditoria, estatística preliminar e engenharia de variáveis.
- [x] Análise exploratória e visualizações Python; CSV preparado para Tableau.
- [ ] Publicar workbook Tableau Public.
- [ ] Inferência estatística e testes de hipóteses.
- [ ] Regressão e previsão tarifária.
- [ ] Machine learning e avaliação.
- [ ] Extensão opcional: dashboard geoespacial de mobilidade.

Fonte: [NYC Open Data — 2017 Yellow Taxi Trip Data](https://data.cityofnewyork.us/Transportation/2017-Yellow-Taxi-Trip-Data/biws-g3hs), recolhidos pela NYC TLC. Os resultados descrevem a amostra, não toda a população. As gorjetas em dinheiro não são registadas. Os alertas não são erros confirmados. Evitar fuga de informação no modelo, especialmente o uso do valor total para prever a tarifa. A documentação e o código independentes foram preparados com assistência de IA; a avaliação oficial permanece separada.
