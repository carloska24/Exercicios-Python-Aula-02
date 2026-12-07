# Condicionais - Exercício 15: Temperatura e umidade
# Carlos Alexandre Duarte Pereira

temperatura = float(input("Temperatura do ambiente em °C: "))
umidade = float(input("Umidade do ambiente em %: "))

if temperatura > 35 and umidade < 30:
    print("ALERTA: temperatura alta e umidade baixa!")
else:
    print("Sem alerta de temperatura alta junto com umidade baixa.")
