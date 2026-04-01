import streamlit as st
import plotly.express as px
import pandas as pd
from dados import buscar_ipca, calcular_acumulado_ano

st.set_page_config(
    page_title="Dashboard IPCA",
    page_icon="📊",
    layout="wide"
)

st.title("Dashboard de Inflação — IPCA")
st.caption("Fonte: Banco Central do Brasil | Série SGS 433")

with st.spinner("Buscando dados do Banco Central..."):
    df = buscar_ipca()
    df = calcular_acumulado_ano(df)

anos_disponiveis = sorted(df["ano"].unique(), reverse=True)
ano_selecionado = st.selectbox("Selecione o ano", anos_disponiveis)

df_ano = df[df["ano"] == ano_selecionado].copy()

col1, col2, col3 = st.columns(3)

ipca_acumulado = df_ano["acumulado"].iloc[-1]
ipca_maior = df_ano["ipca"].max()
ipca_menor = df_ano["ipca"].min()

mes_maior = df_ano.loc[df_ano["ipca"].idxmax(), "data"].strftime("%b/%Y")
mes_menor = df_ano.loc[df_ano["ipca"].idxmin(), "data"].strftime("%b/%Y")

col1.metric("Acumulado no ano", f"{ipca_acumulado:.2f}%")
col2.metric("Maior mensal", f"{ipca_maior:.2f}%", mes_maior)
col3.metric("Menor mensal", f"{ipca_menor:.2f}%", mes_menor)

st.subheader(f"Variação mensal do IPCA — {ano_selecionado}")

fig_mensal = px.bar(
    df_ano,
    x="data",
    y="ipca",
    color="ipca",
    color_continuous_scale=["#1d9e75", "#ffffff", "#e24b4a"],
    color_continuous_midpoint=0,
    labels={"data": "Mês", "ipca": "Variação (%)"},
    text="ipca"
)
fig_mensal.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
fig_mensal.update_layout(
    showlegend=False,
    coloraxis_showscale=False,
    xaxis_tickformat="%b",
    height=400
)
st.plotly_chart(fig_mensal, use_container_width=True)

st.subheader(f"Inflação acumulada no ano — {ano_selecionado}")

fig_acumulado = px.line(
    df_ano,
    x="data",
    y="acumulado",
    markers=True,
    labels={"data": "Mês", "acumulado": "Acumulado (%)"},
    color_discrete_sequence=["#378add"]
)
fig_acumulado.update_layout(
    xaxis_tickformat="%b",
    height=350
)
st.plotly_chart(fig_acumulado, use_container_width=True)

st.subheader("Comparativo anual — acumulado por ano")

acumulado_por_ano = df.groupby("ano").apply(
    lambda g: round(g["acumulado"].iloc[-1], 2)
).reset_index()
acumulado_por_ano.columns = ["ano", "acumulado_anual"]

fig_anual = px.bar(
    acumulado_por_ano,
    x="ano",
    y="acumulado_anual",
    color="acumulado_anual",
    color_continuous_scale=["#1d9e75", "#faeeda", "#e24b4a"],
    labels={"ano": "Ano", "acumulado_anual": "IPCA Acumulado (%)"},
    text="acumulado_anual"
)
fig_anual.update_traces(texttemplate="%{text:.2f}%", textposition="outside")
fig_anual.update_layout(
    coloraxis_showscale=False,
    height=400
)
st.plotly_chart(fig_anual, use_container_width=True)

st.subheader("Dados brutos")
st.dataframe(
    df_ano[["data", "ipca", "acumulado"]].rename(columns={
        "data": "Data",
        "ipca": "Variação Mensal (%)",
        "acumulado": "Acumulado no Ano (%)"
    }),
    use_container_width=True,
    hide_index=True
)