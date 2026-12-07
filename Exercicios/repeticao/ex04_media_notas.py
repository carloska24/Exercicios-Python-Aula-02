# Repetição - Exercício 04: Média de cinco notas
# Carlos Alexandre Duarte Pereira

soma = 0
for i in range(1, 6):
    nota = float(input(f"Digite a nota do aluno {i}: "))
    soma += nota

media = soma / 5
print(f"Média da turma: {media:.2f}")
