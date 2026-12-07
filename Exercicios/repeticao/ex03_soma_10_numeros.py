# Repetição - Exercício 03: Soma de dez números
# Carlos Alexandre Duarte Pereira

soma = 0
for i in range(1, 11):
    numero = float(input(f"Digite o {i}º número: "))
    soma += numero

print(f"Soma total: {soma:.2f}")
