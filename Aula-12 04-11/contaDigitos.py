""" Faça uma função que informe a quantidade de dígitos de um determinado número
inteiro informado. """

def contaDigitos(Numero):
    Digitos = 1
    subtrator = 10

    while(True):
        if(Numero - subtrator < 0):
            return Digitos
        else:
            Digitos += 1
            subtrator *= 10

def main():
    numero = int(input("Digite um número: "))

    digitos = contaDigitos(numero)

    print("O numero", numero,"Possui",digitos,"digito(s).")

main()