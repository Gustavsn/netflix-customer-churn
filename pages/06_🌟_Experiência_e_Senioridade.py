#Importação das bibliotecas e funções
import streamlit as st
import plotly.express as px
import pandas as pd
from utils.carrega_dados import carregar_dados

st.set_page_config(
    page_title='Experiência e senioridade',
    page_icon='📚',
    layout='wide'
)

st.title('Experiência e senioridade')

# Carrega os dados usando a função cacheada
df = carregar_dados()

##---------------------
## Gráfico histogram
##---------------------
st.subheader('📊 Distribuição de Senioridade por Tempo de Experiência')

df['tempo_experiencia'] = df['tempo_experiencia_ti'].str.strip()

ordem_exp = [
    'Menos de 1 ano',
    '1 a 2 anos',
    '2 a 3 anos',
    '3 a 5 anos',
    '5 a 10 anos',
    '10 anos ou mais'
]
df['tempo_experiencia_ti'] = pd.Categorical(df['tempo_experiencia_ti'], categories=ordem_exp, ordered=True)

df_exp_sen = (
    df.groupby(['tempo_experiencia', 'senioridade'])
    .size()
    .reset_index(name='qtd')
)

fig_exp = px.bar(
    df_exp_sen,
    x='tempo_experiencia',
    y='qtd',
    color='senioridade',
    category_orders={'tempo_experiencia': ordem_exp},
    title='Senioridade por Tempo de Experiência',
    labels={'tempo_experiencia': 'Tempo de Experiência', 'qtd': 'Número de Pessoas'},
    barmode='stack'
)
fig_exp.update_layout(xaxis_tickangle=-30)
st.plotly_chart(fig_exp, use_container_width=True)

st.markdown('----')

##---------------------
## Gráfico heatmap
##---------------------
st.subheader('🌡️ Senioridade × tempo de experiência')

df_heat = df.groupby(['senioridade', 'tempo_experiencia']).size().reset_index(name='qtd')

fig_heat = px.density_heatmap(
    df_heat,
    x='tempo_experiencia',
    y='senioridade',
    z='qtd',
    text_auto=True,
    color_continuous_scale='Blues',
    title='Heatmap: Senioridade × Tempo de Experiência'
)

fig_heat.update_layout(
    xaxis_title_text='Tempo de experiência',
    yaxis_title_text='Senioridade',
)

fig_heat.update_coloraxes(colorbar_title='Total de Pessoas')

st.plotly_chart(fig_heat, use_container_width=True)