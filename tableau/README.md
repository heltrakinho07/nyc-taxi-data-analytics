# Tableau visualization / Visualização Tableau

## English

Two alternatives:
1. Public-safe aggregate: connect to `scatter_bins.csv`. Each row is a 0.5-mile distance interval with at least five screened trips. Set X to AVG(mean_distance_mi), Y to AVG(mean_fare_usd), marks to Circle, add distance_bin_lower_mi as a discrete detail dimension, and SUM(trips) to Size. In tooltips expose the distance bin, mean fare, median fare, and count. Do not apply a trend line and interpret it as trip-level correlation. 47 bins cover 22,443 of 22,475 screened trips; 32 are suppressed.
2. Detailed local workbook: after running `python src/eda.py data/2017_Yellow_Taxi_Trip_Data.csv`, connect privately to `outputs/phase_02/tableau_trip_level_LOCAL.csv`. Set trip_distance as X and fare_amount as Y; add local_trip_key to Detail for a mark per trip (or use disaggregated measures). Add duration_minutes or payment_type as optional filters. Do not publicly upload this row-level export unless source permissions explicitly allow it.

Use a clear title, USD and miles in axis labels, readable high-contrast marks, sizes or distinct shapes for additional encoding, plain-language tooltips, and a text summary alongside the figure. Avoid color-only distinctions. Make the title state the scope and year. Example summary: a positive distance–fare association is observed; screened Pearson r = 0.943. This is not a predictive score, and the aggregate dots represent bins.

Public publishing: use the aggregate CSV option, review the workbook and accessible labels, then publish on your own Tableau Public profile and record its actual URL here. No workbook URL has been created or validated yet. Tableau Public makes published data accessible to viewers, so use the aggregate export.

## Português

Duas alternativas:
1. Agregado para publicação: ligar a `scatter_bins.csv`. Cada linha representa um intervalo de 0,5 milha com pelo menos cinco viagens em triagem. Colocar AVG(mean_distance_mi) no eixo X, AVG(mean_fare_usd) no Y, marca Círculo, distance_bin_lower_mi como dimensão discreta em Detalhe e SUM(trips) em Tamanho. Incluir classe, tarifa média, mediana e contagem nas informações do ponto. Não interpretar uma linha de tendência como correlação por viagem. Existem 47 classes abrangendo 22.443 de 22.475 viagens em triagem; 32 foram suprimidas.
2. Workbook detalhado local: depois de executar `python src/eda.py data/2017_Yellow_Taxi_Trip_Data.csv`, ligar privadamente a `outputs/phase_02/tableau_trip_level_LOCAL.csv`. Usar trip_distance em X, fare_amount em Y, local_trip_key em Detalhe para uma marca por viagem (ou medidas desagregadas). Filtrar opcionalmente por duration_minutes ou payment_type. Não publicar este ficheiro por viagem sem autorização explícita da fonte.

Usar título claro, USD e milhas nos eixos, contraste elevado, tamanhos ou formas como codificação adicional, informações legíveis e resumo textual junto ao gráfico. Evitar depender apenas das cores. Identificar o ano e amostra no título. Exemplo: a associação distância–tarifa é positiva; r de Pearson na triagem = 0,943. Não se trata de desempenho preditivo; pontos agregados representam classes.

Para publicar: utilizar a opção agregada, rever acessibilidade e publicar no próprio perfil Tableau Public; depois registar o URL efectivo aqui. Nenhum workbook online foi criado ou validado. Os dados publicados no Tableau Public são acessíveis ao público, pelo que se recomenda o agregado.
