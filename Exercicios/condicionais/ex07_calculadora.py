# Condicionais - Exercício 07: Calculadora
# Carlos Alexandre Duarte Pereira

numero1 = float(input("Primeiro número: "))
numero2 = float(input("Segundo número: "))
operacao = input("Operação (+, -, * ou /): ").strip()

if operacao == "+":
    print("Resultado:", numero1 + numero2)
elif operacao == "-":
    print("Resultado:", numero1 - numero2)
elif operacao == "*":
    print("Resultado:", numero1 * numero2)
elif operacao == "/":
    if numero2 == 0:
        print("Erro: divisão por zero.")
    else:
        print("Resultado:", numero1 / numero2)
else:
    print("Operação inválida.")
