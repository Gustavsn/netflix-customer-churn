#Importação das bibliotecas e funções
import streamlit as st
import plotly.express as px
import pandas as pd
from utils.carrega_dados import carregar_dados, carrega_json

st.set_page_config(
    page_title='Visão Geral',
    page_icon='📈',
    layout='wide'
)

st.title('Visão geral')

# Carrega os dados usando a função cacheada
df = carregar_dados()

#Mapeando a coluna faixa_salarial para valores médioa
faixa_para_valor = {
    'de R$ 101/mês a R$ 2.000/mês':1050,
    'de R$ 1.001/mês a R$ 2.000/mês':1500,
    'de R$ 2.001/mês a R$ 3.000/mês':2500,
    'de R$ 3.001/mês a R$ 4.000/mês':3500,
    'de R$ 4.001/mês a R$ 6.000/mês':5000,
    'de R$ 6.001/mês a R$ 8.000/mês':7000,
    'de R$ 8.001/mês a R$ 12.000/mês':10000,
    'de R$ 12.001/mês a R$ 16.000/mês':14000,
    'de R$ 16.001/mês a R$ 20.000/mês':18000,
    'de R$ 20.001/mês a R$ 25.000/mês':22500,
    'de R$ 25.001/mês a R$ 30.000/mês':27500,
    'de R$ 30.001/mês a R$ 40.000/mês':35000
}

df['salario_medio'] = df['faixa_salarial'].map(faixa_para_valor)

##---------------------
## Gráfico boxplot
##---------------------

st.subheader('📊 Apresentando o box plot do nível profissional de escolaridade')

fig = px.box(df,
    x='nivel_escolaridade',
    y='salario_medio',
    points='all',
    title='Distribuição salarial por nível de escolaridade',
    labels={'salario_medio':'Salário médio (R$)', 'nivel_escolaridade':'Nível escolaridade'},
)

fig.update_layout(
    xaxis_title_text='Nível de escolaridade',
    yaxis_title_text='Salário médio',
    title_x=0.5,
    margin=dict(t=80)
)
st.plotly_chart(fig)

st.markdown("---")

st.subheader('📊 Apresentando o box plot do nível profissional profissional')
#Apresentando um boxplot
fig = px.box(df,
    x='senioridade',
    y='salario_medio',
    points='all',
    title='Distribuição salarial por nível profissional',
    labels={'salario_medio':'Salário médio (R$)', 'senioridade':'Nível profissional'},
)

fig.update_layout(
    xaxis_title_text='Nível de profissional',
    yaxis_title_text='Salário médio',
    title_x=0.5,
    margin=dict(t=80)
)
st.plotly_chart(fig)

st.markdown("---")

##---------------------
## Gráfico coroplético
##---------------------

st.subheader('🗺️ Apresentando o box plot do nível profissional profissional')
#Apresentando um boxplot
df['salario_medio'] = df['faixa_salarial'].map(faixa_para_valor)

#Gráfico coroplético
#
df_estado = df.groupby('uf', as_index=False)['salario_medio'].mean()

# Carregar GeoJSON com os estados brasileiros
geojson = carrega_json()

fig = px.choropleth(
    df_estado,
    geojson=geojson,
    locations='uf',             # Coluna do DataFrame
    featureidkey='properties.sigla',  # Chave no GeoJSON
    color='salario_medio',
    color_continuous_scale='YlGnBu',
    range_color=(df_estado['salario_medio'].min(), df_estado['salario_medio'].max()),
    title='Salário Médio por Estado',
    labels={'salario_medio': 'Salário Médio (R$)'}
)

fig.update_geos(fitbounds="locations", visible=False)
fig.update_layout(margin={"r":0,"t":50,"l":0,"b":0})
st.plotly_chart(fig)

st.markdown("---")

##---------------------
## Gráfico modelo de trabalho
##---------------------

st.subheader('🥧 Proporção por Modelo de Trabalho')

# --- AGRUPAMENTO ---
df_modelo = (
    df['modelo_trabalho']
    .value_counts(normalize=True)
    .reset_index()
    .rename(columns={'modelo_trabalho': 'modelo', 'proportion': 'percentual'})
)

# --- GRÁFICO ---
fig_donut = px.pie(
    df_modelo,
    values='percentual',
    names='modelo',
    hole=0.5,
    title='Distribuição dos Modelos de Trabalho',
    color_discrete_sequence=px.colors.qualitative.Set2
)
fig_donut.update_traces(textinfo='percent+label')

st.plotly_chart(fig_donut, use_container_width=True)