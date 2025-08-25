#Nathalia, Simone, Daniele, Karine




qtd_pediatria = 0
qtd_clinica = 0
qtd_total = 0

resp = (input("Deseja cadastrar um paciente? Digite S para sim ou qualquer tecla para não - ")).strip().upper()

while resp == "S":
    nome = input("Digite o nome do paciente:")
    idade = input("Digite a idade do paciente:")
    medico = input("Digite o nome do medico:")
    especialidade = input("Digite C para clinica médica ou P para pediatria:")

    if especialidade == "P".strip().upper():
        qtd_pediatria += 1
    elif especialidade == "C".strip().upper():
        qtd_clinica += 1
    else:
        print("Inválido!")
        continue

    qtd_total += 1

    resp = (input("Continuar no Cadastro? Digite S para sim ou qualquer tecla para não - ")).strip().upper()

print(f"Quantidade de pacientes do dia: {qtd_total}")
print(f"Quantidade de pacientes clínica médica: {qtd_clinica}")
print(f"Quantidade de pacientes da pediatria: {qtd_pediatria}")








