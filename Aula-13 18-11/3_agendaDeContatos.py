""" 3. Agenda de Contatos por Categoria
Crie um programa que gerencie contatos telefônicos. O dicionário principal deve ter como chaves os nomes das
pessoas, e como valor outro dicionário contendo 'telefone' e 'email'. Escreva uma função busca_contato(agenda,
nome) que exiba as informações do contato pesquisado ou uma mensagem informando que ele não foi encontrado """


agenda = {
    "Andre" : { "telefone" : "3534435580", "email" : "andre123@yahoo.com.br" },
    "Tacio" : { "telefone" : "35991644400", "email" : "tacio341@bol.com.br" },
    "Mateus" : { "telefone" : "35994122454", "email" : "mateus812@terra.com.br" },
    "Gabriel" : { "telefone" : "35995632575", "email" : "gabriel27@gmail.com.br" },
    "Vinicius" : { "telefone" : "35943213430", "email" : "vinicius24@hotmail.com" },
}

def busca_contato(agenda, nome):
    achou = False

    for chave in agenda:
        if(chave == nome):
            print(nome,":\nTelefone:",agenda[nome]["telefone"]," Email:",agenda[nome]["email"])
            achou = True
        
    if(not(achou)):
        print("Contato não localizado.")

def main():
    continuar = True

    while(continuar):
        nome = input("Digite um nome para buscar no dicionário: ")
        busca_contato(agenda,nome)

        if(input("Deseja pesquisar outro nome, S ou N? ").lower() == "n"):
            continuar == False


main()