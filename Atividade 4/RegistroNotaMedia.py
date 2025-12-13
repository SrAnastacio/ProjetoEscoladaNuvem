# Registro de notas e média da turma

quantidade = int(input("Quantos alunos há na turma? "))

soma_notas = 0

for i in range(1, quantidade + 1):
    nota = float(input(f"Digite a nota do aluno {i}: "))
    soma_notas += nota

media = soma_notas / quantidade

print(f"Média da turma: {media:.2f}")
