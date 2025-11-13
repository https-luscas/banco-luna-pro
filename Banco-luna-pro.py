import json
import os

# Caminho do arquivo de dados
ARQUIVO = "contas.json"

# Função para carregar dados salvos
def carregar_contas():
    if os.path.exists(ARQUIVO):
        with open(ARQUIVO, "r") as file:
            return json.load(file)
    else:
        return {}

# Função para salvar as contas no arquivo
def salvar_contas(contas):
    with open(ARQUIVO, "w") as file:
        json.dump(contas, file, indent=4)

# Função para cadastrar novo usuário
def cadastrar(contas):
    usuario = input("Digite um nome de usuário: ").lower()
    if usuario in contas:
        print("1 Usuário já existe!")
    else:
        senha = input("Crie uma senha: ")
        contas[usuario] = {"senha": senha, "saldo": 0}
        salvar_contas(contas)
        print(f" Conta criada com sucesso para {usuario.capitalize()}!")

# Função de login
def login(contas):
    usuario = input("Usuário: ").lower()
    senha = input("Senha: ")
    if usuario in contas and contas[usuario]["senha"] == senha:
        print(f" Login bem-sucedido! Bem-vindo, {usuario.capitalize()}!")
        menu_principal(usuario, contas)
    else:
        print(" Usuário ou senha incorretos!")

# Função para ver saldo
def ver_saldo(usuario, contas):
    print(f" Saldo atual: R${contas[usuario]['saldo']}")

# Função para saque
def sacar(usuario, contas):
    valor = float(input("Valor do saque: "))
    if valor > contas[usuario]["saldo"]:
        print(" Saldo insuficiente!")
    else:
        contas[usuario]["saldo"] -= valor
        salvar_contas(contas)
        print(f" Saque de R${valor} realizado com sucesso!")

# Função para depósito
def depositar(usuario, contas):
    valor = float(input("Valor do depósito: "))
    contas[usuario]["saldo"] += valor
    salvar_contas(contas)
    print(f" Depósito de R${valor} realizado com sucesso!")

# Menu principal após login
def menu_principal(usuario, contas):
    while True:
        print("\n=== MENU ===")
        print("1 - Ver saldo")
        print("2 - Sacar")
        print("3 - Depositar")
        print("4 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            ver_saldo(usuario, contas)
        elif opcao == "2":
            sacar(usuario, contas)
        elif opcao == "3":
            depositar(usuario, contas)
        elif opcao == "4":
            print(" Saindo do sistema... até logo!")
            break
        else:
            print(" Opção inválida!")

# Função principal
def banco():
    contas = carregar_contas()
    while True:
        print("\n=== BANCO LUNA PRO  ===")
        print("1 - Cadastrar novo usuário")
        print("2 - Fazer login")
        print("3 - Sair")
        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            cadastrar(contas)
        elif opcao == "2":
            login(contas)
        elif opcao == "3":
            print(" Encerrando sistema...")
            break
        else:
            print(" Opção inválida!")

banco()


