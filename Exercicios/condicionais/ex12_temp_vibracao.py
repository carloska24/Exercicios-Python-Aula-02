# Condicionais - Exercício 12: Temperatura e vibração
# Carlos Alexandre Duarte Pereira

temperatura = float(input("Temperatura da máquina em °C: "))
vibracao = float(input("Vibração da máquina em mm/s: "))

if temperatura > 80 or vibracao > 15:
    print("ALERTA: temperatura ou vibração acima do limite!")
else:
    print("Temperatura e vibração dentro dos limites.")
