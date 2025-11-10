import pandas as pd

def calcular_lucro():
    custos = pd.read_csv("custos.csv")["valor"].sum()
    receitas = pd.read_csv("receitas.csv")["valor"].sum()
    return receitas - custos

def resumo_financeiro():
    custos = pd.read_csv("custos.csv")
    receitas = pd.read_csv("receitas.csv")

    total_custos = custos["valor"].sum()
    total_receitas = receitas["valor"].sum()
    lucro = total_receitas - total_custos

    print("\n=== RESUMO FINANCEIRO ===")
    print(f"Total de custos: R$ {total_custos:.2f}")
    print(f"Total de receitas: R$ {total_receitas:.2f}")
    print(f"Lucro: R$ {lucro:.2f}")

    print("\nCustos por categoria:")
    print(custos.groupby("categoria")["valor"].sum())

def saldo_estoque():
    try:
        df = pd.read_csv("estoque.csv")
    except FileNotFoundError:
        print("Nenhum dado de estoque encontrado.")
        return

    df["quantidade"] = df["quantidade"].astype(float)

    entradas = df[df["tipo"] == "entrada"].groupby("item")["quantidade"].sum()
    saidas = df[df["tipo"] == "saida"].groupby("item")["quantidade"].sum()

    saldo = entradas.subtract(saidas, fill_value=0)

    print("\n=== SALDO DE ESTOQUE ===")
    for item, qtd in saldo.items():
        print(f"{item}: {qtd:.2f} unidades")