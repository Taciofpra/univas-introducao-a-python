""" 6. Mini Sistema de Cadastro e Consulta
Crie um programa estruturado com funções para gerenciar uma lista de cadastro de usuários. Cada usuário deve ser
armazenado em um dicionário com as chaves 'id', 'nome' e 'idade'. O programa principal deve permitir:
 Cadastrar um novo usuário (armazenando em uma lista global de usuários).
 Listar todos os usuários cadastrados de forma formatada.
 Buscar um usuário pelo ID e retornar seus dado """

agenda = [
    {"id" : "001", "nome" : "Andre", "idade": 45},
    {"id" : "002", "nome" : "Gabriel", "idade": 20},
    {"id" : "003", "nome" : "Mateus", "idade": 22},
    {"id" : "004", "nome" : "Tacio", "idade": 27},
    {"id" : "005", "nome" : "Vinicius", "idade": 23},
]

def cadastrar_usuario():
    id = input("Digite o ID do novo usuário: ")
    nome = input("Digite o nome do novo usuário: ")
    idade = int(input("Digite a idade do novo usuário: "))

    agenda.append({"id" : id, "nome" : nome, "idade": idade})
    print("\n\n")

def lista_usuario():
    print("Nomes cadastrados: ")
    print("-------------------------")

    for item in agenda:
        print(item["nome"])

    print("-------------------------\n")

def busca_usuario():
    achou = False

    id = input("Digite o ID a ser buscado: ")

    for item in agenda:
        if(item["id"] == id):
            print("\n\nID:",item["id"],"\nNome:",item["nome"],"\nIdade:",item["idade"],"\n\n")
            achou = True

    if not achou:
        print("\n\nID não localizado.\n\n")

def main():
    continuar = True

    while continuar:
        print("1 - Cadastrar um novo usuário")
        print("2 - Listar todos os usuários cadastrados de forma formatada")
        print("3 - Buscar um usuário pelo ID e retornar seus dado")
        print("4 - Sair")
        print("____________________________________________________________\n")
        opcao = int(input("Selecione uma opcao: "))

        match(opcao):
            case 1:
                cadastrar_usuario()
            case 2:
                lista_usuario()
            case 3:
                busca_usuario()
            case _:
                continuar = False

main()