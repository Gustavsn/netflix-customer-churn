
import pandas as pd

def tratar_dados(df):
    # Criar uma cópia dos dados originais
    df = df.copy()

    # Padronizar os nomes das colunas
    df.columns = df.columns.str.strip().str.lower()

    # Garantir que a coluna churned seja numérica
    df["churned"] = pd.to_numeric(df["churned"], errors="raise")

    # Criar uma coluna com o status do cliente
    df["status_churn"] = df["churned"].map({
        1: "Cancelou",
        0: "Ativo"
    })

    return df


# Carregar o dataset original
df = pd.read_csv("dataset/netflix_customer_churn.csv")

# Aplicar o tratamento
df_tratado = tratar_dados(df)

# Salvar o dataset tratado
df_tratado.to_csv(
    "dataset/netflix_customer_churn_tratado.csv",
    index=False
)

print("Tratamento concluído!")
print("Total de clientes:", len(df_tratado))
print("\nDistribuição dos clientes:")
print(df_tratado["status_churn"].value_counts())
