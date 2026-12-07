# Condicionais - Exercício 06: Vendas de imóveis
# Carlos Alexandre Duarte Pereira

vendas2022 = int(input("Quantidade de imóveis vendidos em 2022: "))
vendas2023 = int(input("Quantidade de imóveis vendidos em 2023: "))

if vendas2022 < 0 or vendas2023 < 0:
    print("As vendas não podem ser negativas.")
elif vendas2022 == 0:
    print("Não é possível calcular a variação percentual com vendas de 2022 iguais a zero.")
else:
    variacao = (vendas2023 - vendas2022) / vendas2022 * 100
    print(f"Variação: {variacao:.2f}%")
    if variacao > 20:
        print("Bonificação para o time de vendas.")
    # A partir de 2%, há pequena bonificação.
    elif variacao >= 2:
        print("Pequena bonificação para time de vendas.")
    elif variacao >= -10:
        print("Planejamento de políticas de incentivo às vendas.")
    else:
        print("Corte de gastos.")
