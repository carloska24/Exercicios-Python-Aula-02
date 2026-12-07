# Condicionais - Exercício 08: Desconto na compra
# Carlos Alexandre Duarte Pereira

nome = input("Nome do cliente: ")
valor = float(input("Valor da compra: "))

if valor < 0:
    print("O valor da compra não pode ser negativo.")
else:
    if valor < 100:
        taxa = 0
    elif valor < 500:
        taxa = 0.05
    elif valor < 1000:
        taxa = 0.10
    else:
        taxa = 0.15

    desconto = valor * taxa
    total = valor - desconto
    print("Cliente:", nome)
    print(f"Desconto: {taxa * 100:.0f}% (R$ {desconto:.2f})")
    print(f"Valor a pagar: R$ {total:.2f}")
