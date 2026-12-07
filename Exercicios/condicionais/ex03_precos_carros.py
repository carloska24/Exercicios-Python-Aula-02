# Condicionais - Exercício 03: Preços de carros
# Carlos Alexandre Duarte Pereira

preco1 = float(input("Preço médio do carro no primeiro ano: "))
preco2 = float(input("Preço médio do carro no segundo ano: "))
preco3 = float(input("Preço médio do carro no terceiro ano: "))

maior = preco1
menor = preco1
if preco2 > maior:
    maior = preco2
if preco3 > maior:
    maior = preco3
if preco2 < menor:
    menor = preco2
if preco3 < menor:
    menor = preco3

print(f"Maior preço: R$ {maior:.2f}")
print(f"Menor preço: R$ {menor:.2f}")
