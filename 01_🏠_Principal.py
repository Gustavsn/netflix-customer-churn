import streamlit as st
from utils.carrega_dados import carregar_dados

st.set_page_config(
    page_title="State of Data Brasil",
    page_icon="✨",
    layout="wide"
)

st.title("State of Data Brasil: Análise de Profissionais de Dados")

# Carrega os dados usando a função cacheada
df = carregar_dados()

st.markdown(f"""
Bem-vindo(a) ao **State of Data Brasil**!

Este aplicativo interativo foi desenvolvido para explorar e visualizar os principais insights sobre o mercado de trabalho de profissionais de dados no Brasil. Através de dados detalhados, buscamos responder a perguntas cruciais como:

* **Quais tecnologias são mais demandadas e utilizadas?**
* **Como as faixas salariais se correlacionam com as habilidades e experiências?**
* **Existem tendências regionais ou de gênero no setor?**

Nosso objetivo é fornecer uma ferramenta clara e intuitiva para que estudantes, profissionais da área e recrutadores possam compreender melhor o cenário atual e tomar decisões informadas.

---

### Como Navegar:

Utilize o menu de navegação na **barra lateral (esquerda)** para explorar as diferentes seções do aplicativo:

* **📊 Dashboard de Análise:** Explore a distribuição de tecnologias, cargos e outras métricas gerais.
* **📈 Salários & Tendências:** Mergulhe em análises salariais, entendendo as remunerações por diferentes fatores.
* **📝 Relatórios Detalhados:** Acesse insights mais aprofundados sobre tópicos específicos.
            
O seu conjunto de dados tem as seguintes dimensões:
- **Linhas:** `{df.shape[0]}` 📊
- **Colunas:** `{df.shape[1]}` 📈

Agradecemos a sua visita e esperamos que encontre informações valiosas aqui!
""")

st.header("Visão Geral dos Dados Principais")
st.dataframe(df.head())

st.sidebar.header("Navegação")
# As páginas são detectadas automaticamente se estiverem na pasta 'pages'
# Ou você pode usar st.page_link para links mais explícitos