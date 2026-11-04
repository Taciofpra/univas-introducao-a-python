""" Crie um dicionário "d" e coloque nele os dados fornecidos pelo usuário: nome, idade,
telefone, endereço. Também usando "d", imprima todos os itens do dicionário no
formato chave: valor, ordenado pela chave """


def main():
    d ={
        "nome" : "",
        "idade" : "",
        "telefone" : "",
        "Endereço" : ""
    }

    d["nome"] = input("Digite seu nome: ")
    d["idade"] = input("Digite sua idade")
    d["telefone"] = input("Digite seu telefone: ")
    d["Endereço"] = input("Digite seu endereço")

    print(d)

main()