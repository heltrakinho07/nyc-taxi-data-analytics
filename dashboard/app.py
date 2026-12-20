"""Streamlit dashboard backed exclusively by published aggregate results."""
import json
from pathlib import Path
import pandas as pd
import plotly.express as px
import streamlit as st

ROOT=Path(__file__).resolve().parents[1]
summary=json.loads((ROOT/"results/phase_03/summary.json").read_text())
hist=pd.read_csv(ROOT/"results/phase_03/fare_distribution.csv")
st.set_page_config(page_title="NYC taxi | Statistical inference",layout="wide")
st.title("NYC taxi | Statistical inference")
lang=st.sidebar.radio("Language / Idioma",["English","Português"])
pt=lang=="Português"
names={"raw":"Original","screened":"Triagem" if pt else "Screened","screened_standard_rate":"Triagem · tarifa padrão" if pt else "Screened · standard rate"}
scope=st.selectbox("Amostra" if pt else "Analysis scope",list(names),format_func=names.get)
v=summary["scenarios"][scope]
cols=st.columns(4)
cols[0].metric("Cartão" if pt else "Credit card",f"${v['card']['mean']:.2f}",f"n={v['card']['n']:,}")
cols[1].metric("Dinheiro" if pt else "Cash",f"${v['cash']['mean']:.2f}",f"n={v['cash']['n']:,}")
cols[2].metric("Diferença" if pt else "Mean difference",f"${v['difference_usd']:.2f}")
cols[3].metric("p-value",f"{v['p_value_two_sided']:.2e}")
st.caption(("IC 95% de Welch" if pt else "95% Welch confidence interval")+f": ${v['ci95_low']:.2f} to ${v['ci95_high']:.2f} | Hedges g={v['hedges_g']:.3f}")
tab=hist[hist.scope.eq(scope)].copy()
fig=px.bar(tab,x="fare_bin_usd",y="percent",color="payment",barmode="group",labels={"fare_bin_usd":"Fare / Tarifa (USD)","percent":"Group share / Percentagem","payment":"Payment / Pagamento"},color_discrete_map={"Card":"#195D86","Cash":"#C46B28"})
st.plotly_chart(fig,use_container_width=True)
st.caption("Células com menos de 5 registos foram ocultadas." if pt else "Cells containing fewer than 5 observations are suppressed.")
st.info("Comparação observacional, não causal. O pagamento não foi atribuído aleatoriamente." if pt else "Observational comparison, not causation. Payment assignment was not randomized.")
st.download_button("Descarregar resumo" if pt else "Download summary",json.dumps(v,indent=2),file_name="welch_result.json")
