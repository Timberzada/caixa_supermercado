# ===========================
# FUNÇÕES
# ===========================

def exibir_menu():

    print("===MENU=== \n1- Nova Venda. \n2- Relatório. \n3- Sair.")

    while True:

        opcao = int(input("Digite qual opção você deseja: "))

        match opcao:
            case 1: 
                print("Abrindo nova venda.")
                return 1
            case 2:
                print(f"Gerando relatório. \n- Cliente: {nome_cliente} \n- Valor Total: {calcular_total(carrinho):.2f}")
            case 3:
                print("Saindo.")
                break
            case _:
                print("Opção Inválida.")

def ler_carrinho():

    qtd_produtos = int(input("Digite a quantidade de produtos que você deseja levar: "))

    carrinho = []

    for i in range(qtd_produtos):
            nome_produto = input(f"Digite o nome do produto {i+1}: ")
            valor_produto = float(input(f"Digite o valor deste produto {i+1}: "))
            quantidade_produto = int(input(f"Digite a quantidade adquirida do produto {i+1}: "))
            carrinho.append([nome_produto, valor_produto, quantidade_produto])
    return carrinho

def calcular_total(carrinho):

    total = 0

    for produto in carrinho:
        valor_unitario = produto[1]
        quantidade = produto[2]
        total += valor_unitario * quantidade
    return total


def carrinho_compra(carrinho):

    print("===CARRINHO=== \n[1] - Ver carrinho. \n[2] - Fechar conta. \n[3] - Sair.")

    while True:
        opcao2 = int(input("Digite qual opção você deseja: "))

        match opcao2:

            case 1:
                print(carrinho)
            case 2:
                print(f"Fechando conta... \nValor total: {calcular_total(carrinho):.2f}")
            case 3:
                print("Saindo...")
                break
            case _:
                print("Opção Inválida")


# ===========================
# ESTRUTURA
# ===========================

while True:

    if exibir_menu() == 1:
        print ("=== BEM-VINDO AO CAIXA DA LOJA ===")
        nome_cliente = input("Digite o nome do cliente: ")
        carrinho = ler_carrinho()
        if carrinho_compra(carrinho) == 3:
            exibir_menu()