""" Faça uma função que retorne o reverso de um número inteiro informado. Por exemplo:
127 -> 721 """

def contaDigitos(Numero):
    Digitos = 1
    subtrator = 10

    while(True):
        if(Numero - subtrator < 0):
            print("digitos: ", Digitos)
            return Digitos
        else:
            Digitos += 1
            subtrator *= 10


def inverte(Numero, digitos):
    numero = []

    for i in range(digitos, 0, -1):
        digito = 0
        aux = 0
        casaDecimal = 1

        if(Numero - 10 < 0):
            numero.append(Numero)
        else: 
            for j in range(digitos-1):
                casaDecimal *= 10

            contador = 1

            while(Numero - aux > casaDecimal):
                aux += casaDecimal
                digito += 1

            numero.append(digito)
            Numero -= aux
            digitos -= 1

    invertido = 0
    i = len(numero)

    print("\n ------------- \n ")
    
    for i in range(len(numero), 0, -1):
        casaDecimal = pow(10, i-1)

        invertido += numero[i-1] * casaDecimal

    return invertido
        

        
    


def main():
    numero = int(input("Digite um numero: "))
    numero = inverte(numero, contaDigitos(numero))

    print("Numero invertido: ", numero)

main()




