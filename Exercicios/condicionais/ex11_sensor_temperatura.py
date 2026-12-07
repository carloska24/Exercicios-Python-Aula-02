# Condicionais - Exercício 11: Temperatura da máquina
# Carlos Alexandre Duarte Pereira

nome = input("Nome da máquina: ")
temperatura = float(input("Temperatura atual em °C: "))

print("Máquina:", nome)
if temperatura < 40:
    print("Operação normal")
elif temperatura < 60:
    print("Atenção")
elif temperatura <= 80:
    print("Alerta de aquecimento")
else:
    print("Temperatura crítica")
    print("ALERTA: verificar imediatamente a máquina!")
