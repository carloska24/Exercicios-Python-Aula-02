# Condicionais - Exercício 14: Desconto para cliente VIP
# Carlos Alexandre Duarte Pereira

valor = float(input("Valor da compra: "))
vip = input("O cliente é VIP? (S/N): ").strip().upper()

if valor < 0:
    print("O valor da compra não pode ser negativo.")
elif vip != "S" and vip != "N":
    print("Resposta inválida. Digite S ou N.")
else:
    if valor > 500 or vip == "S":
        desconto = valor * 0.10
    else:
        desconto = 0

    total = valor - desconto
    print(f"Desconto: R$ {desconto:.2f}")
    print(f"Valor a pagar: R$ {total:.2f}")
