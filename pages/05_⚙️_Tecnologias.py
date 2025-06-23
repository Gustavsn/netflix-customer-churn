#Importação das bibliotecas e funções
import streamlit as st
import plotly.express as px
from utils.carrega_dados import carregar_dados, obter_faixas_salariais, obter_ordem_faixas

st.set_page_config(
    page_title='Tecnologias',
    page_icon='🖥️',
    layout='wide'
)

st.title('Análise das tecnologias')

# Carrega os dados usando a função cacheada
df = carregar_dados()

##---------------------
## Gráfico linguagem de programação x uso
##---------------------

#Definindo as faixas salariais
ordem_faixas = obter_ordem_faixas()

# Criando uma visualização dos sobre as linguagens
df['tecnologias_separadas'] = df['tecnologias'].str.split(', ').apply(
    lambda x: [item.strip() for item in x] if isinstance(x, list) else x
)

# 2. Usar explode para criar uma nova linha para cada linguagem
#Criando uma linha para cada linguagem apresentada na coluna separada por ,
df_explodido = df.explode('tecnologias_separadas')

# 3. Remover linhas onde 'Linguagens_Separadas' é NaN (se houver, após o explode)
# Isso acontece se a coluna original já era NaN e o split/explode manteve.
df_explodido.dropna(subset=['tecnologias_separadas'], inplace=True)

# 4. Opcional: Remover espaços extras de cada linguagem após o explode, caso ainda existam
df_explodido['tecnologias_separadas'] = df_explodido['tecnologias_separadas'].str.strip()

contagem_linguagem = df_explodido['tecnologias_separadas'].value_counts().reset_index()

contagem_linguagem.columns = ['Tecnologias', 'Contagem']
fig = px.bar(contagem_linguagem,
    x='Tecnologias',
    y='Contagem',
    title='Frequência de Uso de Linguagens de Programação',
    labels={'Tecnologias': 'Tecnologias', 'Contagem': 'Quantidade'},
    color='Contagem',
    color_continuous_scale=px.colors.sequential.Viridis
)

fig.update_layout(xaxis_title_text='Tecnologias',
    yaxis_title_text='Quantidade',
    title_x=0.5 # Centraliza o título
) 
fig.update_xaxes(tickangle=45) # Gira os rótulos do eixo x

st.plotly_chart(fig)

st.markdown("---")

##---------------------
## Gráfico linguagem de programação x uso (filtrado pela faixa salarial)
##---------------------

# 1. Filtrar o DataFrame pela faixa salarial mais alta

faixa_salario_selecionada = st.selectbox('Selecione uma faixa salarial', ordem_faixas)

df_alta_salario = df[df['faixa_salarial'] == faixa_salario_selecionada].copy() # Usar .copy() para evitar SettingWithCopyWarning

# 2. Aplicar a lógica de split e explode nas tecnologias para o DataFrame filtrado
df_alta_salario['tecnologias_separadas'] = df_alta_salario['tecnologias'].str.split(', ').apply(
    lambda x: [item.strip() for item in x] if isinstance(x, list) else x
)

df_explodido_alta_salario = df_alta_salario.explode('tecnologias_separadas')

# 3. Remover linhas onde 'tecnologias_separadas' é NaN
df_explodido_alta_salario.dropna(subset=['tecnologias_separadas'], inplace=True)

# 4. Remover espaços extras
df_explodido_alta_salario['tecnologias_separadas'] = df_explodido_alta_salario['tecnologias_separadas'].str.strip()

# 5. Obter as contagens de cada tecnologia para a faixa salarial alta
contagem_tecnologias_alta_salario = df_explodido_alta_salario['tecnologias_separadas'].value_counts().reset_index()
contagem_tecnologias_alta_salario.columns = ['Tecnologias', 'Contagem']

# 6. Gerar o gráfico de barras com Plotly Express
fig = px.bar(contagem_tecnologias_alta_salario,
             x='Tecnologias',
             y='Contagem',
             title=f'Tecnologias Usadas por Quem Ganha {faixa_salario_selecionada}',
             labels={'Tecnologias': 'Tecnologias', 'Contagem': 'Quantidade'},
             color='Contagem',
             color_continuous_scale=px.colors.sequential.Viridis,
)

fig.update_layout(xaxis_title_text='Tecnologias',
                  yaxis_title_text='Quantidade',
                  title_x=0.5) # Centraliza o título
fig.update_xaxes(tickangle=45) # Gira os rótulos do eixo x

st.plotly_chart(fig)