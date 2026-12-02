""" Desenvolva um programa que utilize um dicionário onde a chave é o nome do produto e o valor é o seu preço. Escreva
uma função atualiza_preco(catalogo, produto, novo_preco) que verifique se o produto já existe no dicionário: se existir,
atualize o preço; caso contrário, adicione-o com o novo preço. """

catalogo = {
    "Banana" : 10.0,
    "Nescau" : 15.0,
    "Chocolate": 10.0,
    "Shampoo" : 30.0
}

def atualiza_preco(catalogo, prod, precoNovo):
    achou = False
    for chave, valor in catalogo.items():
        if chave == prod:
            achou = True
            catalogo[prod] = precoNovo

    if not achou:
        catalogo[prod] = precoNovo


def main():

    continuar = True

    while continuar:
        nome = input("Digite o nome do produto: ")
        valor = float(input("Digite o valor do produto: "))
        atualiza_preco(catalogo, nome, valor)
        
        if(input("Deseja continuar? S ou N: ").lower() == 'n'):
            continuar = False

        print(catalogo)
        
main()