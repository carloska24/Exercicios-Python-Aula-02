# Repetição - Exercício 05: Temperatura de dez máquinas
# Carlos Alexandre Duarte Pereira

soma = 0
acima80 = 0
for i in range(1, 11):
    temperatura = float(input(f"Temperatura da máquina {i} em °C: "))
    soma += temperatura
    if temperatura > 80:
        acima80 += 1

media = soma / 10
print("Máquinas acima de 80 °C:", acima80)
print(f"Temperatura média: {media:.2f} °C")
