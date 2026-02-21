import streamlit as st
import pandas as pd
import plotly.express as px

# -----------------------------
# CONFIG
# -----------------------------
st.set_page_config(
    page_title="Dashboard Logístico",
    layout="wide"
)

st.title("📦 Dashboard Logístico - Performance de Entregas")

# -----------------------------
# LOAD DATA
# -----------------------------
df = pd.read_csv("entregas_fake.csv")

df['data_pedido'] = pd.to_datetime(df['data_pedido'])
df['data_envio'] = pd.to_datetime(df['data_envio'])
df['data_entrega_prevista'] = pd.to_datetime(df['data_entrega_prevista'])
df['data_entrega_real'] = pd.to_datetime(df['data_entrega_real'])

# Lead Time
df['lead_time'] = (df['data_entrega_real'] - df['data_envio']).dt.days

# -----------------------------
# KPIs
# -----------------------------
total_entregas = len(df)

otif = (df['status_entrega'] == "On Time").mean() * 100

lead_time_medio = df['lead_time'].mean()

frete_medio = df['valor_frete'].mean()

distancia_media = df['distancia_km'].mean()

# -----------------------------
# KPI CARDS
# -----------------------------
col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total Entregas", f"{total_entregas:,}")
col2.metric("OTIF", f"{otif:.2f}%")
col3.metric("Lead Time Médio", f"{lead_time_medio:.1f} dias")
col4.metric("Frete Médio", f"R$ {frete_medio:.2f}")
col5.metric("Distância Média", f"{distancia_media:.0f} km")

st.divider()

# -----------------------------
# ATRASOS POR TRANSPORTADORA
# -----------------------------
st.subheader("Atrasos por Transportadora")

df_atraso = (
    df[df['status_entrega']=="Atrasado"]
    .groupby("transportadora")
    .size()
    .reset_index(name="qtd_atrasos")
)

fig1 = px.bar(
    df_atraso,
    x="transportadora",
    y="qtd_atrasos"
)

st.plotly_chart(fig1, use_container_width=True)

# -----------------------------
# VOLUME POR REGIÃO
# -----------------------------
st.subheader("Volume por Região")

df_regiao = (
    df.groupby("regiao")
    .size()
    .reset_index(name="volume")
)

fig2 = px.pie(
    df_regiao,
    names="regiao",
    values="volume"
)

st.plotly_chart(fig2, use_container_width=True)

# -----------------------------
# EVOLUÇÃO MENSAL
# -----------------------------
st.subheader("Volume Mensal")

df['mes'] = df['data_pedido'].dt.to_period('M').astype(str)

df_mes = (
    df.groupby("mes")
    .size()
    .reset_index(name="volume")
)

fig3 = px.line(
    df_mes,
    x="mes",
    y="volume"
)

st.plotly_chart(fig3, use_container_width=True)