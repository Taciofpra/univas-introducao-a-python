""" 4. Filtrando Alunos Aprovados (Listas e Dicionários)
Crie uma função filtra_aprovados(lista_alunos) que receba uma lista de dicionários, onde cada dicionário representa
um aluno com as chaves 'nome' e 'media'. A função deve retornar uma lista de tuplas contendo apenas o nome e a
média dos alunos com média maior ou igual a 7.0 """

lista_alunos = [
    {"nome" : "Andre", "media": 10.0},
    {"nome" : "Gabriel", "media": 8.0},
    {"nome" : "Mateus", "media": 7.0},
    {"nome" : "Tacio", "media": 3.0},
    {"nome" : "Vinicius", "media": 5.0}
]

def filtra_aprovados(lista_alunos):
    tLista = []

    for aluno in lista_alunos:
        if aluno["media"] >= 7:
            tLista.append((aluno["nome"], aluno["media"]))

    return tLista

def main():
    acimaMedia = []
    acimaMedia = filtra_aprovados(lista_alunos)

    print(acimaMedia)

main()