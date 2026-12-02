
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Visão Geral - Netflix", layout="wide")

st.title("Visão Geral")
st.write("Análise dos cancelamentos de clientes da Netflix.")

# Carregar os dados
df = pd.read_csv("dataset/netflix_customer_churn.csv")

# Padronizar a coluna de cancelamento
df["status_churn"] = df["churned"].astype(str).str.strip().str.lower()

df["status_churn"] = df["status_churn"].replace({
    "1": "Cancelou",
    "true": "Cancelou",
    "yes": "Cancelou",
    "churned": "Cancelou",
    "0": "Ativo",
    "false": "Ativo",
    "no": "Ativo",
    "not churned": "Ativo"
})


# Filtros interativos
st.subheader("Filtros")

col1, col2 = st.columns(2)

with col1:
    plano_selecionado = st.selectbox(
        "Tipo de assinatura:",
        ["Todos"] + sorted(df["subscription_type"].dropna().unique().tolist())
    )

with col2:
    regiao_selecionada = st.selectbox(
        "Região:",
        ["Todas"] + sorted(df["region"].dropna().unique().tolist())
    )

# Aplicar os filtros
if plano_selecionado != "Todos":
    df = df[df["subscription_type"] == plano_selecionado]

if regiao_selecionada != "Todas":
    df = df[df["region"] == regiao_selecionada]

# Indicadores principais
total_clientes = len(df)
total_cancelados = (df["status_churn"] == "Cancelou").sum()
percentual = (total_cancelados / total_clientes) * 100

col1, col2, col3 = st.columns(3)

col1.metric("Total de clientes", total_clientes)
col2.metric("Clientes que cancelaram", total_cancelados)
col3.metric("Percentual de cancelamento", f"{percentual:.1f}%")

st.divider()

# Gráfico 1: clientes ativos e cancelados
st.subheader("1. Clientes ativos x cancelados")

dados_status = df["status_churn"].value_counts().reset_index()
dados_status.columns = ["Status", "Quantidade"]

grafico_status = px.pie(
    dados_status,
    names="Status",
    values="Quantidade",
    title="Distribuição dos clientes"
)

st.plotly_chart(grafico_status, use_container_width=True)

# Gráfico 2: cancelamentos por tipo de assinatura
st.subheader("2. Cancelamentos por tipo de assinatura")

cancelamentos_plano = df[df["status_churn"] == "Cancelou"]

dados_plano = (
    cancelamentos_plano["subscription_type"]
    .value_counts()
    .reset_index()
)
dados_plano.columns = ["Tipo de assinatura", "Cancelamentos"]

grafico_plano = px.bar(
    dados_plano,
    x="Tipo de assinatura",
    y="Cancelamentos",
    title="Quantidade de cancelamentos por plano",
    text_auto=True
)

st.plotly_chart(grafico_plano, use_container_width=True)

# Gráfico 3: cancelamentos por região
st.subheader("3. Cancelamentos por região")

dados_regiao = (
    cancelamentos_plano["region"]
    .value_counts()
    .reset_index()
)
dados_regiao.columns = ["Região", "Cancelamentos"]

grafico_regiao = px.bar(
    dados_regiao,
    x="Região",
    y="Cancelamentos",
    title="Quantidade de cancelamentos por região",
    text_auto=True
)

st.plotly_chart(grafico_regiao, use_container_width=True)

st.write(
    "Interpretação: os gráficos permitem observar a proporção de clientes "
    "que cancelaram e identificar os planos e regiões com maior quantidade "
    "de cancelamentos."
)
