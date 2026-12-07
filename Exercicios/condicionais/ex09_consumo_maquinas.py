# Condicionais - Exercício 09: Consumo das máquinas
# Carlos Alexandre Duarte Pereira

nome = input("Nome da máquina: ")
potencia = float(input("Potência em kW: "))
horas = float(input("Horas de funcionamento: "))

if potencia < 0 or horas < 0:
    print("A potência e as horas não podem ser negativas.")
else:
    consumo = potencia * horas
    print("Máquina:", nome)
    print(f"Consumo: {consumo:.2f} kWh")
    if consumo < 100:
        print("Baixo consumo")
    elif consumo < 300:
        print("Consumo moderado")
    else:
        print("Alto consumo")
