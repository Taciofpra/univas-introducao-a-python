""" Escreva um programa para ler o ano de nascimento de uma pessoa e escrever uma
mensagem que diga se ela poderá ou não votar este ano """

def main():
    nascimento = int(input("Digite seu ano de nascimento: "))
    idade = 2026-nascimento

    if(idade > 16):
        print("Pode votar!")
    else:
        print("Não pode votar..")

main()