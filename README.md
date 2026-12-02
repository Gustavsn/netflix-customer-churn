# Análise de Cancelamento de Clientes da Netflix

## Sobre o projeto

Este projeto foi desenvolvido como atividade acadêmica e tem como objetivo analisar o cancelamento de assinaturas de clientes da Netflix (*Customer Churn*), utilizando Python, Pandas, Plotly e Streamlit.

Através dos dados, foram criadas visualizações para identificar características dos clientes que cancelaram suas assinaturas.

## Dataset

O conjunto de dados possui 5.000 registros e 14 colunas, contendo informações como:

- Idade e gênero dos clientes;
- Tipo de assinatura;
- Horas assistidas;
- Região;
- Dispositivo utilizado;
- Valor mensal da assinatura;
- Método de pagamento;
- Gênero favorito;
- Situação do cancelamento.

## Tratamento dos dados

O tratamento foi realizado utilizando Pandas, através do arquivo `tratamento.py`.

Foram realizadas as seguintes operações:

- Padronização dos nomes das colunas;
- Conversão da coluna de cancelamento para formato numérico;
- Criação da coluna `status_churn`, identificando clientes ativos e clientes que cancelaram;
- Exportação do conjunto de dados tratado.

## Análises realizadas

O dashboard apresenta análises sobre:

- Distribuição de clientes ativos e cancelados;
- Cancelamentos por tipo de assinatura;
- Cancelamentos por região;
- Relação entre horas assistidas e cancelamento;
- Cancelamentos por dispositivo;
- Tempo desde o último acesso;
- Cancelamentos por faixa etária;
- Gêneros favoritos dos clientes que cancelaram.

## Tecnologias utilizadas

- Python
- Pandas
- Plotly
- Streamlit

## Como executar o projeto

1. Clone o repositório:
   ```bash
   git clone https://github.com/Gustavsn/netflix-customer-churn.git
   ```

2. Acesse a pasta do projeto:
   ```bash
   cd netflix-customer-churn
   ```

3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```

4. Execute o tratamento dos dados:
   ```bash
   python tratamento.py
   ```

5. Inicie o dashboard:
   ```bash
   streamlit run "01_🏠_Principal.py"
   ```
