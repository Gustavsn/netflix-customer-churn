
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Perfil dos Clientes", layout="wide")

st.title("Perfil dos Clientes")
st.write("Análise das características dos clientes que cancelaram.")

df = pd.read_csv("dataset/netflix_customer_churn.csv")

# Identificar clientes que cancelaram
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

cancelados = df[df["status_churn"] == "Cancelou"].copy()

# Criar faixas etárias
cancelados["faixa_etaria"] = pd.cut(
    cancelados["age"],
    bins=[0, 20, 30, 40, 50, 100],
    labels=["Até 20", "21 a 30", "31 a 40", "41 a 50", "Acima de 50"]
)

# Filtro de região
regioes = ["Todas"] + sorted(cancelados["region"].dropna().unique().tolist())

regiao_selecionada = st.selectbox(
    "Filtrar por região:",
    regioes
)

if regiao_selecionada != "Todas":
    cancelados = cancelados[
        cancelados["region"] == regiao_selecionada
    ]

# Gráfico 7: cancelamentos por faixa etária
st.subheader("7. Cancelamentos por faixa etária")

dados_idade = (
    cancelados["faixa_etaria"]
    .value_counts()
    .sort_index()
    .reset_index()
)

dados_idade.columns = ["Faixa etária", "Cancelamentos"]

grafico_idade = px.bar(
    dados_idade,
    x="Faixa etária",
    y="Cancelamentos",
    title="Cancelamentos por faixa etária",
    text_auto=True
)

st.plotly_chart(grafico_idade, use_container_width=True)

# Gráfico 8: gêneros favoritos
st.subheader("8. Gêneros favoritos dos clientes que cancelaram")

dados_genero = (
    cancelados["favorite_genre"]
    .value_counts()
    .reset_index()
)

dados_genero.columns = ["Gênero favorito", "Clientes"]

grafico_genero = px.bar(
    dados_genero,
    x="Gênero favorito",
    y="Clientes",
    title="Gêneros favoritos entre clientes cancelados",
    text_auto=True
)

st.plotly_chart(grafico_genero, use_container_width=True)

st.write(
    "Interpretação: os gráficos permitem identificar as faixas etárias "
    "e os gêneros favoritos mais frequentes entre os clientes que cancelaram."
)
