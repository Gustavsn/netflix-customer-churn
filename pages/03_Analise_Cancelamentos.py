
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Análise de Cancelamentos", layout="wide")

st.title("Análise de Cancelamentos")
st.write("Investigação dos fatores relacionados ao cancelamento de clientes.")

df = pd.read_csv("dataset/netflix_customer_churn_tratado.csv")

cancelados = df[df["status_churn"] == "Cancelou"]

# Gráfico 4: horas assistidas e cancelamentos
st.subheader("4. Horas assistidas pelos clientes")

grafico_horas = px.box(
    df,
    x="status_churn",
    y="watch_hours",
    color="status_churn",
    title="Horas assistidas por status do cliente",
    labels={
        "status_churn": "Status do cliente",
        "watch_hours": "Horas assistidas"
    }
)

st.plotly_chart(grafico_horas, use_container_width=True)

st.write(
    "Interpretação: os clientes que cancelaram assistiam, em média, "
    "5,92 horas, enquanto os clientes ativos assistiam 17,45 horas. "
    "Isso indica uma relação entre menor tempo de uso e cancelamento."
)

# Gráfico 5: cancelamentos por dispositivo
st.subheader("5. Cancelamentos por dispositivo")

dados_dispositivo = (
    cancelados["device"]
    .value_counts()
    .reset_index()
)

dados_dispositivo.columns = ["Dispositivo", "Cancelamentos"]

grafico_dispositivo = px.bar(
    dados_dispositivo,
    x="Dispositivo",
    y="Cancelamentos",
    title="Cancelamentos por dispositivo",
    text_auto=True
)

st.plotly_chart(grafico_dispositivo, use_container_width=True)

st.write(
    "Interpretação: o tablet apresentou a maior quantidade de "
    "cancelamentos, com 524 clientes, seguido pelo laptop, com 521. "
    "Entretanto, as diferenças entre os dispositivos são pequenas."
)

# Gráfico 6: cancelamentos por tempo desde o último acesso
st.subheader("6. Último acesso dos clientes")

grafico_acesso = px.histogram(
    cancelados,
    x="last_login_days",
    nbins=20,
    title="Dias desde o último acesso dos clientes que cancelaram",
    labels={"last_login_days": "Dias desde o último acesso"}
)

st.plotly_chart(grafico_acesso, use_container_width=True)

st.write(
    "Interpretação: os clientes que cancelaram ficaram, em média, "
    "38,31 dias sem acessar a plataforma. Esse resultado reforça que "
    "um período maior de inatividade pode estar relacionado ao cancelamento."
)
