# Condicionais - Exercício 05: Desconto nos combustíveis
# Carlos Alexandre Duarte Pereira

litros = float(input("Quantidade de litros: "))
tipo = input("Combustível (E - etanol, D - diesel, G - gasolina): ").strip().upper()

if litros < 0:
    print("A quantidade de litros não pode ser negativa.")
elif tipo != "E" and tipo != "D" and tipo != "G":
    print("Tipo de combustível inválido.")
else:
    if tipo == "E":
        preco = 1.70
        if litros >= 15:
            taxa = 0.04
        else:
            taxa = 0.03
    elif tipo == "D":
        preco = 2.00
        if litros >= 15:
            taxa = 0.05
        else:
            taxa = 0.03
    else:
        preco = 4.50
        if litros >= 20:
            taxa = 0.03
        else:
            taxa = 0

    desconto = preco * litros * taxa
    total = preco * litros - desconto
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Valor a pagar: R$ {total:.2f}")
