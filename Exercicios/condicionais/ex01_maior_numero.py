# Condicionais - Exercício 01: Maior entre dois números
# Carlos Alexandre Duarte Pereira

numero1 = float(input("Digite o primeiro número: "))
numero2 = float(input("Digite o segundo número: "))

if numero1 > numero2:
    print("Maior número:", numero1)
elif numero2 > numero1:
    print("Maior número:", numero2)
else:
    print("Os dois números são iguais:", numero1)
