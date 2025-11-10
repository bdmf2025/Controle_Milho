import csv
from datetime import datetime
from analise import calcular_lucro, resumo_financeiro, saldo_estoque

def registrar_dado(arquivo, dados, cabecalho):
    try:
        with open(arquivo, "a", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=cabecalho)
            if f.tell() == 0:
                writer.writeheader()
            writer.writerow(dados)
        print("✅ Registro salvo com sucesso!")
    except Exception as e:
        print("Erro ao salvar:", e)

def registrar_estoque():
    print("\n=== Controle de Estoque ===")
    item = input("Nome do item (ex: milho seco): ")
    quantidade = float(input("Quantidade (ex: 500): "))
    tipo = input("Tipo (entrada/saida): ").lower()

    if tipo not in ["entrada", "saida"]:
        print("Tipo inválido! Use 'entrada' ou 'saida'.")
        return

    observacao = input("Observação (opcional): ")
    data = datetime.today().strftime("%Y-%m-%d")

    dados = {
        "item": item,
        "quantidade": quantidade,
        "data": data,
        "tipo": tipo,
        "observacao": observacao
    }

    registrar_dado("estoque.csv", dados, ["item", "quantidade", "data", "tipo", "observacao"])

def menu():
    while True:
        print("\n=== Sistema de Controle de Milho ===")
        print("1 - Registrar custo")
        print("2 - Registrar receita")
        print("3 - Calcular lucro")
        print("4 - Ver resumo financeiro")
        print("5 - Controle de estoque")
        print("6 - Ver saldo de estoque")
        print("0 - Sair")

        op = input("Escolha: ")

        if op == "1":
            descricao = input("Descrição: ")
            categoria = input("Categoria: ")
            valor = float(input("Valor (R$): "))
            data = datetime.today().strftime("%Y-%m-%d")
            registrar_dado("custos.csv", {"descricao": descricao, "categoria": categoria, "valor": valor, "data": data}, ["descricao", "categoria", "valor", "data"])

        elif op == "2":
            descricao = input("Descrição: ")
            valor = float(input("Valor (R$): "))
            data = datetime.today().strftime("%Y-%m-%d")
            registrar_dado("receitas.csv", {"descricao": descricao, "valor": valor, "data": data}, ["descricao", "valor", "data"])

        elif op == "3":
            print(f"💵 Lucro atual: R$ {calcular_lucro():.2f}")

        elif op == "4":
            resumo_financeiro()

        elif op == "5":
            registrar_estoque()

        elif op == "6":
            saldo_estoque()

        elif op == "0":
            break

        else:
            print("Opção inválida!")

if __name__ == "__main__":
    menu()