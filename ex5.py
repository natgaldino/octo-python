def calcularMediaAlunos(alunos):
    soma_notas = 0
    qtdAlunos =  len(alunos)

    for aluno in alunos:
        nome = aluno["nome"]
        nota = aluno["nota"]
        soma_notas += nota
        print(f"Nome: {nome}, nota: {nota}")

    media = soma_notas/qtdAlunos
    return media

alunos = [
    {"nome": "Alice", "nota": 8},
    {"nome": "Bob", "nota": 7},
    {"nome": "Carol", "nota": 9},
    {"nome": "Davi", "nota": 6}
    ]

media_notas = calcularMediaAlunos(alunos)
print(f"Média da turma: {media_notas}")