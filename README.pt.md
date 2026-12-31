# NYC Taxi Data Analytics

[English](README.md) | **Português**

![Python](https://img.shields.io/badge/Python-3776AB?style=flat&logo=python&logoColor=white) ![Pandas](https://img.shields.io/badge/Pandas-150458?style=flat&logo=pandas) ![NumPy](https://img.shields.io/badge/NumPy-013243?style=flat&logo=numpy) ![Matplotlib](https://img.shields.io/badge/Matplotlib-11557C?style=flat) ![SciPy](https://img.shields.io/badge/SciPy-0054A6?style=flat&logo=scipy) ![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?style=flat&logo=jupyter) ![Streamlit](https://img.shields.io/badge/Streamlit-ready-FF4B4B?style=flat&logo=streamlit) ![Plotly](https://img.shields.io/badge/Plotly-dashboard-3F4F75?style=flat&logo=plotly)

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

## Fase 03 — Inferência estatística

O CSV é idêntico ao da Fase 02 (22.699 viagens, não as 408.294 indicadas na descrição do curso). O teste t bilateral de Welch comparou as tarifas por cartão (15.265 viagens; média 13,43 USD) e dinheiro (7.267; 12,21 USD). Diferença: 1,22 USD, IC 95% 0,87–1,56 USD, p=6,80e-12; g de Hedges=0,092. A triagem e o filtro por tarifa padrão preservam a associação positiva. A análise é observacional, não um teste A/B aleatorizado nem evidência causal.

- [Notebook](notebooks/03_statistical_inference.ipynb) · [Python](src/inference.py) · [Resultados](results/phase_03/summary.json)
- [Análise PT](reports/phase_03/analysis.pt.md) · [EN](reports/phase_03/analysis.en.md) · [Resumos executivos](reports/phase_03/)
- [Intervalos de confiança](visualizations/phase_03/welch_confidence_intervals.svg) · [Distribuição](visualizations/phase_03/fare_distribution.svg)
- [Dashboard Streamlit e Plotly](dashboard/README.md) · [HTML interactivo](docs/index.html) (pronto para alojamento estático, ainda não publicado como site). Tableau é apenas opcional.

```bash
python src/inference.py data/2017_Yellow_Taxi_Trip_Data.csv
pip install -r dashboard/requirements.txt
streamlit run dashboard/app.py
```

## Fase 04 — Regressão linear múltipla

Executada na amostra de 22.699 viagens. A referência exploratória apresenta R² 0,8683 (MAE 2,13 USD), mas usa observações de teste para estimar as médias das rotas. O modelo com histórico de treino e características de treino fora da dobra apresenta R² 0,6602 e MAE 3,45 USD na tarifa limitada, ou R² 0,6256 e MAE 3,51 USD na tarifa original. A análise é exploratória, não é um estimador tarifário em produção.

- [Notebook de regressão](notebooks/04_fare_regression.ipynb) · [Python](src/regression.py) · [Resultados agregados](results/phase_04/summary.json)
- [Resumo executivo PT](reports/phase_04/executive_summary.pt.md) · [EN](reports/phase_04/executive_summary.en.md)

```bash
python src/regression.py
jupyter notebook notebooks/04_fare_regression.ipynb
```

## Roteiro

- [x] Inspecção, auditoria, estatística preliminar e engenharia de variáveis.
- [x] Análise exploratória e visualizações Python; CSV preparado para Tableau.
- [x] Visualizações em Python; guia Tableau mantido como opcional.
- [x] Inferência estatística e testes de hipóteses.
- [x] Código do dashboard agregado (Streamlit e HTML Plotly); alojamento pendente.
- [x] Regressão e previsão tarifária; avaliação sem fuga de informação.
- [ ] Machine learning e avaliação.
- [ ] Extensão opcional: dashboard geoespacial de mobilidade.

Fonte: [NYC Open Data — 2017 Yellow Taxi Trip Data](https://data.cityofnewyork.us/Transportation/2017-Yellow-Taxi-Trip-Data/biws-g3hs), recolhidos pela NYC TLC. Os resultados descrevem a amostra, não toda a população. As gorjetas em dinheiro não são registadas. Os alertas não são erros confirmados. Evitar fuga de informação no modelo, especialmente o uso do valor total para prever a tarifa. A documentação e o código independentes foram preparados com assistência de IA; a avaliação oficial permanece separada.
