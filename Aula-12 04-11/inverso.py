""" Faça uma função que retorne o reverso de um número inteiro informado. Por exemplo:
127 -> 721 """

def contaDigitos(Numero):
    Digitos = 1
    subtrator = 10

    while(True):
        if(Numero - subtrator < 0):
            return Digitos
        else:
            Digitos += 1
            contador *= 10

def inverte(Numero, digitos):
    numero = []

    for i in range(digitos):
        tbc = 0
    


def main():
    numero = int(input("Digite um numero: "))
    numero = inverte(numero, contaDigitos(numero))

main()