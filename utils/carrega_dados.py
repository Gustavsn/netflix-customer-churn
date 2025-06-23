import pandas as pd
import streamlit as st
import requests

@st.cache_data
def carregar_dados():
    # Substitua pelo caminho correto do seu arquivo
    df_original = pd.read_csv('./dataset/State_of_data_2023.csv')

    df = pd.DataFrame()
    df['idade'] = df_original['(\'P1_a \', \'Idade\')']
    df['genero'] = df_original['(\'P1_b \', \'Genero\')']
    df['raca'] = df_original['(\'P1_c \', \'Cor/raca/etnia\')']
    df['vive_brasil'] = df_original['(\'P1_g \', \'vive_no_brasil\')']
    df['estado_mora'] = df_original['(\'P1_i \', \'Estado onde mora\')']
    df['uf'] = df_original['(\'P1_i_1 \', \'uf onde mora\')']
    df['nivel_escolaridade'] = df_original['(\'P1_l \', \'Nivel de Ensino\')']
    df['area_formacao'] = df_original['(\'P1_m \', \'Área de Formação\')']
    df['situacao_atual'] = df_original['(\'P2_a \', \'Qual sua situação atual de trabalho?\')']
    df['setor'] = df_original['(\'P2_b \', \'Setor\')']
    df['faixa_salarial'] = df_original['(\'P2_h \', \'Faixa salarial\')']
    df['tempo_experiencia_dados'] = df_original['(\'P2_i \', \'Quanto tempo de experiência na área de dados você tem?\')']
    df['tempo_experiencia_ti'] = df_original['(\'P2_j \', \'Quanto tempo de experiência na área de TI/Engenharia de Software você teve antes de começar a trabalhar na área de dados?\')']
    #Ajustando a coluna experiência de dados
    df['tempo_experiencia_ti'] = df['tempo_experiencia_ti'].fillna('Não informado')
    df['tempo_experiencia_ti'] = df['tempo_experiencia_ti'].str.replace('Não tive experiência na área de TI/Engenharia de Software antes de começar a trabalhar na área de dados', 'Sem experiência dados')
    df['salario_abaixo_mercado'] = df_original['(\'P2_l_2 \', \'Salário atual não corresponde ao mercado\')']
    df['flexibilidade_remoto'] = df_original['(\'P2_o_4 \', \'Flexibilidade de trabalho remoto\')']
    df['cientista_dados'] = df_original['(\'P3_b_4 \', \'Cientista de Dados/Data Scientist\')']
    df['dba'] = df_original['(\'P3_b_5 \', \'Database Administrator/DBA\')']
    df['analista_bi'] = df_original['(\'P3_b_6 \', \'Analista de Business Intelligence/BI\')']
    df['arquiteto_dados'] = df_original['(\'P3_b_7 \', \'Arquiteto de Dados/Data Architect\')']
    df['data_product_manager'] = df_original['(\'P3_b_8 \', \'Data Product Manager/DPM\')']
    df['business_analyst'] = df_original['(\'P3_b_9 \', \'Business Analyst\')']
    df['remuneracao'] = df_original['(\'P2_o_1 \', \'Remuneração/Salário\')']
    df['cargo'] = df_original['(\'P2_f \', \'Cargo Atual\')']
    df['senioridade'] = df_original['(\'P2_g \', \'Nivel\')']
    df['tecnologias'] = df_original['(\'P4_d \', \'Quais das linguagens listadas abaixo você utiliza no trabalho?\')']
    #Ajuste de valor para os gráficos...
    df['tecnologias'] = df['tecnologias'].str.replace('Não utilizo nenhuma das linguagens listadas','Nenhuma das listadas')

    #Coluna modelo de trabalho e seus ajustes
    mapa_modelo_trabalho = {
        'Modelo híbrido flexível (o funcionário tem liberdade para escolher quando estar no escritório presencialmente)':'Híbrido flexível',
        'Modelo híbrido com dias fixos de trabalho presencial':'Híbrído rígido',
        'Modelo 100% remoto':'100% remoto',
        'Modelo 100% presencial':'100% presencial'
    }
    df['modelo_trabalho'] = df_original["('P2_r ', 'Atualmente qual a sua forma de trabalho?')"]
    df['modelo_trabalho'] = df['modelo_trabalho'].map(mapa_modelo_trabalho)
    df['modelo_trabalho'] = df['modelo_trabalho'].fillna('Não informado')

    #Apagando linhas com valores nulos
    df.dropna(subset=['faixa_salarial'], inplace=True)
    df.dropna(subset=['uf'],inplace=True)

    #Realizando alguns preenchimentos
    df['senioridade'].fillna('Não informado')

    return df

@st.cache_data
def carrega_json():
    url = 'https://raw.githubusercontent.com/codeforamerica/click_that_hood/master/public/data/brazil-states.geojson'
    return requests.get(url).json()

@st.cache_data
def obter_faixas_salariais(df):
    # Ordena a faixa salarial corretamente
    ordem_faixas = obter_ordem_faixas()
    return ordem_faixas, pd.Categorical(df['faixa_salarial'], categories=ordem_faixas, ordered=True)

@st.cache_data
def obter_ordem_faixas():
    ordem_faixas = [
        'de R$ 101/mês a R$ 2.000/mês',
        'de R$ 1.001/mês a R$ 2.000/mês',
        'de R$ 2.001/mês a R$ 3.000/mês',
        'de R$ 3.001/mês a R$ 4.000/mês',
        'de R$ 4.001/mês a R$ 6.000/mês',
        'de R$ 6.001/mês a R$ 8.000/mês',
        'de R$ 8.001/mês a R$ 12.000/mês',
        'de R$ 12.001/mês a R$ 16.000/mês',
        'de R$ 16.001/mês a R$ 20.000/mês',
        'de R$ 20.001/mês a R$ 25.000/mês',
        'de R$ 25.001/mês a R$ 30.000/mês',
        'de R$ 30.001/mês a R$ 40.000/mês',
    ]
    return ordem_faixas