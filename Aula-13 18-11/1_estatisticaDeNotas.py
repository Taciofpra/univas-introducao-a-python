""" Crie um programa que receba em uma lista as notas de 5 alunos. Implemente uma função chamada
analisa_notas(lista_notas) que retorne uma tupla auxendo: a média da turma, a maior nota e a menor nota. Exiba
esses resultados na tela. """

def analisa_notas(lista_notas):
    maior = lista_notas[1]
    menor = lista_notas[1]
    media = 0

    #calcula media
    for nota in lista_notas:
        media += nota

    media /= len(lista_notas)

    #localiza maior e menor
    for nota in lista_notas:
        if nota < menor:
            menor = nota

        if nota > maior:
            maior = nota

    #cria e retorna tupla
    estatisticas = (media, maior, menor)

    return estatisticas 

#Função principal
def main():
    notas = []

    #Entrada de dados
    for i in range(5):
        notas.append(float(input(f"Digite a nota {i+1}: ")))

    #processamento de dados
    tEstatisticas = analisa_notas(notas)

    #Variavel auxiliar para saida de dados
    aux = 0

    #Saida de dados
    for item in tEstatisticas:
        if aux == 0:
            print("Media: ", item)
            aux +=1
        elif aux == 1:
            print("Maior nota: ", item)
            aux +=1
        else:
            print("Menor nota: ", item)

#Rodando a main
main()