# Dashboard / Painel interactivo

This dashboard reads only the published aggregate Phase 03 outputs; no private trip data, authentication or Tableau dependency.

```bash
pip install -r dashboard/requirements.txt
streamlit run dashboard/app.py
```

For a static alternative open `docs/index.html` in a browser. It contains the same aggregate results, interactive scope selection and Plotly.js charts (internet connection needed to load the Plotly.js CDN). It has an HTML table fallback if the CDN is unavailable. The HTML is ready for static hosting via GitHub Pages; Pages and Streamlit Cloud deployment are not activated here.

PT: Instala as dependências e executa o comando acima para abrir o painel localmente. A alternativa HTML depende apenas da CDN do Plotly.js; se falhar, a tabela permanece disponível. Não há dependência do Tableau. Os ficheiros foram preparados e os scripts Python verificados sintacticamente; Streamlit e Plotly Python não estavam instalados no ambiente original, pelo que a aplicação não foi testada em execução.
