""" Escreva um programa que verifique a validade de uma senha fornecida pelo usuário. A
senha válida é o número 1234. Devem ser impressas as seguintes mensagens:
a. ACESSO PERMITIDO caso a senha seja válida.
b. ACESSO NEGADO caso a senha seja inválida. """

def validaSenha(Senha):
    if(Senha == "1234"):
        print("Acesso Autorizado")
    else:
        print("Acesso Negado.")

def main():
    senha = input("Digite a senha: ")

    validaSenha(senha)

main()