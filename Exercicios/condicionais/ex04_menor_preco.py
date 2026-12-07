# Condicionais - Exercício 04: Menor preço
# Carlos Alexandre Duarte Pereira

preco1 = float(input("Preço do produto 1: "))
preco2 = float(input("Preço do produto 2: "))
preco3 = float(input("Preço do produto 3: "))

menor = preco1
if preco2 < menor:
    menor = preco2
if preco3 < menor:
    menor = preco3

# Se houver empate, mostra todos os produtos com o menor preço.
print(f"Menor preço: R$ {menor:.2f}")
if preco1 == menor:
    print("Produto 1 tem o menor preço.")
if preco2 == menor:
    print("Produto 2 tem o menor preço.")
if preco3 == menor:
    print("Produto 3 tem o menor preço.")
