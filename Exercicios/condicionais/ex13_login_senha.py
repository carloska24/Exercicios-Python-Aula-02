# Condicionais - Exercício 13: Usuário e senha
# Carlos Alexandre Duarte Pereira

usuario = input("Nome de usuário: ")
senha = input("Senha: ")

if usuario == "admin" and senha == "1234":
    print("Acesso permitido.")
else:
    print("Acesso negado.")
