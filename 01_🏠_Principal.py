
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Netflix Customer Churn",
    page_icon="📊",
    layout="wide"
)

st.title("Análise de Cancelamento de Clientes da Netflix")

st.write("""
Este projeto tem como objetivo analisar os dados de clientes da Netflix,
identificando padrões relacionados ao cancelamento de assinaturas.

Através de gráficos e indicadores, buscamos compreender quais fatores
podem estar associados à saída dos clientes da plataforma.
""")

st.header("Sobre o conjunto de dados")

df = pd.read_csv("dataset/netflix_customer_churn_tratado.csv")

col1, col2 = st.columns(2)

col1.metric("Quantidade de clientes", len(df))
col2.metric("Quantidade de informações", len(df.columns))

st.subheader("Visualização dos dados")

st.dataframe(df.head(), use_container_width=True)

st.subheader("Análises disponíveis")

st.write("""
- **Visão Geral:** indicadores e distribuição dos cancelamentos.
- **Análise de Cancelamentos:** horas assistidas, dispositivos e último acesso.
- **Perfil dos Clientes:** faixas etárias e gêneros favoritos.
""")

st.info("Selecione uma das páginas no menu lateral para explorar as análises.")
