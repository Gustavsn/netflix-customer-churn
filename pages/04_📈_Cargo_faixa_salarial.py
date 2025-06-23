#Importação das bibliotecas e funções
import streamlit as st
import plotly.express as px
import pandas as pd
from utils.carrega_dados import carregar_dados, obter_faixas_salariais

st.set_page_config(
    page_title='Análise cargos faixas salariais',
    page_icon='📈',
    layout='wide'
)

st.title('🌞 Análise cargos faixas salariais')

# Carrega os dados usando a função cacheada
df = carregar_dados()


#organizando as faixas salariais
faixa_map = {
        'de R$ 101/mês a R$ 2.000/mês': 'Faixa 1',
        'de R$ 1.001/mês a R$ 2.000/mês': 'Faixa 2',
        'de R$ 2.001/mês a R$ 3.000/mês': 'Faixa 3',
        'de R$ 3.001/mês a R$ 4.000/mês': 'Faixa 4',
        'de R$ 4.001/mês a R$ 6.000/mês': 'Faixa 5',
        'de R$ 6.001/mês a R$ 8.000/mês': 'Faixa 6',
        'de R$ 8.001/mês a R$ 12.000/mês': 'Faixa 7',
        'de R$ 12.001/mês a R$ 16.000/mês': 'Faixa 8',
        'de R$ 16.001/mês a R$ 20.000/mês': 'Faixa 9',
        'de R$ 20.001/mês a R$ 25.000/mês': 'Faixa 10',
        'de R$ 25.001/mês a R$ 30.000/mês': 'Faixa 11',
        'de R$ 30.001/mês a R$ 40.000/mês': 'Faixa 12',
    }

ordem_faixas, df['faixa_salarial'] = obter_faixas_salariais(df)
df['faixa_id'] = df['faixa_salarial'].map(faixa_map)

# Filtros dinâmicos
st.sidebar.header('Filtros')

generos = st.sidebar.multiselect('Gênero', options=sorted(df['genero'].dropna().unique()), default=None, key="selecao_genero")
estados = st.sidebar.multiselect('Estado', options=sorted(df['estado_mora'].dropna().unique()), default=None, key="selecao_estado")
senioridades = st.sidebar.multiselect('Senioridade', options=sorted(df['senioridade'].dropna().unique()), default=None, key="selecao_senioridade")
cargos = st.sidebar.multiselect('Cargo', options=sorted(df['cargo'].dropna().unique()), default=None, key="selecao_cargo")

df_filtrado = df.copy()

if generos:
    df_filtrado = df_filtrado[df_filtrado['genero'].isin(generos)]
if estados:
    df_filtrado = df_filtrado[df_filtrado['estado_mora'].isin(estados)]
if senioridades:
    df_filtrado = df_filtrado[df_filtrado['senioridade'].isin(senioridades)]
if cargos:
    df_filtrado = df_filtrado[df_filtrado['cargo'].isin(cargos)]

# --- AGRUPAMENTO E GRÁFICO ---
df_count = df_filtrado.groupby(['cargo', 'genero', 'faixa_id']).size().reset_index(name='qtd')

if df_count.empty:
    st.warning("Nenhum dado encontrado com os filtros selecionados.")
else:
    fig = px.sunburst(
        df_count,
        path=['cargo', 'genero', 'faixa_id'],
        values='qtd',
        color='genero',
        color_discrete_map={
            'Masculino': '#4B9CD3',
            'Feminino': '#F58CB3',
            'Prefere não dizer': '#BFBFBF',
            'Outro': '#A2C4C9'
        },
        title='Distribuição por Cargo, Gênero e Faixa Salarial',
        height=1000        
    )

    fig.update_layout(
        title_x=0.4
    )
    st.plotly_chart(fig, use_container_width=True)

    # --- LEGENDA EXPLICATIVA ---
    with st.expander("ℹ️ Ver legenda das faixas salariais"):
        legenda = pd.DataFrame.from_dict(faixa_map, orient='index', columns=['Faixa']).reset_index()
        legenda.columns = ['Descrição Salarial', 'Código da Faixa']
        st.dataframe(legenda, use_container_width=True)

