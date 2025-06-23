#Importação das bibliotecas e funções
import streamlit as st
import plotly.express as px
import pandas as pd
from utils.carrega_dados import carregar_dados, obter_faixas_salariais

st.set_page_config(
    page_title='Análise salarial',
    page_icon='💰',
    layout='wide'
)

st.title('Análise salarial')

# Carrega os dados usando a função cacheada
df = carregar_dados()

##---------------------
## Gráfico histogram
##---------------------

st.subheader('📉 Faixas salariais por gênero')

#obtendo as faixas salariais do utils e a ordem das classes...
ordem_faixas, df['faixa_salarial'] = obter_faixas_salariais(df) 

#Colunas para filtros...
col_um_heat, col_dois_heat, col_tres_heat = st.columns(3)
#Filtros
cargos = col_um_heat.multiselect('Cargo', options=sorted(df['cargo'].dropna().unique()), default=None, key='selecao_cargos')
estados = col_dois_heat.multiselect('Estado', options=sorted(df['estado_mora'].dropna().unique()), default=None, key='selecao_estados')
senioridades = col_tres_heat.multiselect('Senioridade', options=sorted(df['senioridade'].dropna().unique()), default=None, key='selecao_senioridade')

# --- Sidebar com filtros ---
# st.sidebar.title('Filtros')

# cargos = st.sidebar.multiselect('Cargo', options=sorted(df['cargo'].dropna().unique()), default=None, key='selecao_cargos')
# estados = st.sidebar.multiselect('Estado', options=sorted(df['estado_mora'].dropna().unique()), default=None, key='selecao_estados')
# senioridades = st.sidebar.multiselect('Senioridade', options=sorted(df['senioridade'].dropna().unique()), default=None, key='selecao_senioridade')

# Aplica os filtros
df_filtrado = df.copy()
if cargos:
    df_filtrado = df_filtrado[df_filtrado['cargo'].isin(cargos)]
if estados:
    df_filtrado = df_filtrado[df_filtrado['estado_mora'].isin(estados)]
if senioridades:
    df_filtrado = df_filtrado[df_filtrado['senioridade'].isin(senioridades)]

# --- Gráfico: faixa salarial x gênero ---
st.title('Distribuição de Faixa Salarial por Gênero')

fig = px.histogram(
    df_filtrado,
    x='faixa_salarial',
    color='genero',
    barmode='group',
    category_orders={'faixa_salarial': ordem_faixas},
    labels={'faixa_salarial': 'Faixa Salarial', 'genero': 'Gênero'},
    title='Contagem por Faixa Salarial (segmentado por gênero)',
)

fig.update_layout(
    title_x=0.5,
    yaxis_title_text='Total de Pessoas',
    margin=dict(t=80)
)

st.plotly_chart(fig, use_container_width=True)

st.markdown("---")

##---------------------
## Gráfico empilhados
##---------------------

ordem, df['faixa_salarial'] = obter_faixas_salariais(df)

st.subheader("📊 Proporção de Gêneros por Faixa Salarial")

# Agrupar os dados
df_genero_faixa = (
    df.groupby(['faixa_salarial', 'genero'])
    .size()
    .reset_index(name='qtd')
)

# Calcular a proporção de cada gênero dentro da faixa
df_genero_faixa['percentual'] = df_genero_faixa.groupby('faixa_salarial')['qtd'].transform(lambda x: x / x.sum() * 100)

# Gráfico
fig_barra = px.bar(
    df_genero_faixa,
    x='faixa_salarial',
    y='percentual',
    color='genero',
    category_orders={'faixa_salarial': list(df['faixa_salarial'].cat.categories)},
    labels={'faixa_salarial': 'Faixa Salarial', 'percentual': '% dentro da faixa'},
    title='Proporção de Gêneros em cada Faixa Salarial',
    text=df_genero_faixa['percentual'].round(1).astype(str) + '%'
)

fig_barra.update_layout(barmode='stack', yaxis_title='Percentual (%)', xaxis_tickangle=-45)
st.plotly_chart(fig_barra, use_container_width=True)