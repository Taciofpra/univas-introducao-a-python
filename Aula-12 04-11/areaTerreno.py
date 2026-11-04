""" Faça um programa que tenha uma função chamada área (), que receba as dimensões
de um terreno retangular (largura e comprimento) e mostre a área do terreno. """

def calculaArea(l, c):
    return l*c

def main():
    largura = int(input("Digite a largura do terreno: "))
    comprimento = int(input("Digite o comprimento do terreno: "))

    area = calculaArea(largura, comprimento)

    print("Area do terreno: ",area)

main()