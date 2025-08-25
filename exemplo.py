""""Uma escola deseja fornecer a cada professor um programa que leia o nome e as notas de um aluno em determinada disciplina,
mostre a média anual do aluno e se ele foi aprovado ou reprovado “A média da escola é 7.0”.
O PROGRAMA DEVE PERGUNTAR AO PROFESSOR A QUANTIDADE DE ALUNOS QUE A TURMA TEM. Ao final do programa informe a média da turma naquela disciplina.

"""

quantidade_alunos = int(input("Quantos alunos tem na turma? "))

soma_medias = 0  # variável para acumular as médias dos alunos

for i in range(quantidade_alunos):
    print(f"Aluno {i+1}:")
    nome = input("Digite o nome do aluno: ")
    nota1 = float(input("Digite a primeira nota: "))
    nota2 = float(input("Digite a segunda nota: "))

    media = (nota1 + nota2) / 2
    soma_medias += media  # acumula a média para depois calcular a média da turma

    if media >= 7:
        print(f"{nome} foi APROVADO com média {media:.1f}")
    else:
        print(f"{nome} foi REPROVADO com média {media:.1f}")

# cálculo da média da turma
media_turma = soma_medias / quantidade_alunos
print(f"A média da turma foi {media_turma:.1f}")
