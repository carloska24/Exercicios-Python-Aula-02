# Condicionais - Exercício 10: Meta do vendedor
# Carlos Alexandre Duarte Pereira

nome = input("Nome do vendedor: ")
meta = float(input("Meta mensal: "))
vendas = float(input("Valor total vendido: "))

if meta <= 0:
    print("A meta deve ser maior que zero.")
elif vendas < 0:
    print("As vendas não podem ser negativas.")
else:
    percentual = vendas / meta * 100
    print("Vendedor:", nome)
    print(f"Percentual da meta: {percentual:.2f}%")
    if percentual < 80:
        print("Abaixo da meta")
    elif percentual < 100:
        print("Próximo da meta")
    elif percentual < 120:
        print("Meta atingida")
    else:
        print("Meta superada")
