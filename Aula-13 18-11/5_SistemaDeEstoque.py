""" 5. Sistema de Estoque (Dicionários e Funções)
Desenvolva um sistema de controle de estoque usando um dicionário onde a chave é o código do produto e o valor é
uma lista [nome, quantidade, preco. Crie uma funções:
 adicionar_produto(estoque, codigo, nome, qtd, preco) """

estoque = {
    "001" : [10, "Banana", 32.5],
    "003" : [10, "Nescau", 32.5],
    "004" : [10, "Chocolate", 32.5],
    "005" : [10, "Shampoo", 32.5]
}

def adicionar_produto(estoque, codigo, nome, qtd, preco):
    estoque[codigo] = [nome, qtd, preco]

def main():

    continuar = True

    while(continuar):
        codigo = input("Digite o codigo do novo produto: ")
        nome = (input("Digite o nome do novo produto: "))
        qtd = int(input("Digite a quantidade do estoque do novo produto: "))
        preco = float(input("Digite o preço do novo produto: "))

        adicionar_produto(estoque, codigo, nome, qtd, preco)

        if(input("Deseja adicionar outro produto, S ou N? ").lower() == "n"):
            continuar = False

    print(estoque)


main()