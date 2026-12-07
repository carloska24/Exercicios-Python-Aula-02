# Condicionais - Exercício 02: Crescimento da produção
# Carlos Alexandre Duarte Pereira

percentual = float(input("Digite o percentual de crescimento da produção: "))

if percentual > 0:
    print("Houve crescimento da produção.")
elif percentual < 0:
    print("Houve decrescimento da produção.")
else:
    print("Não houve alteração na produção.")
