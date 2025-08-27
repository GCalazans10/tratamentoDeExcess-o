# Menu simples usando apenas if/else (sem try/except)

def menu():
    print("\n=== CARDÁPIO ===")
    print("1 - Pizza")
    print("2 - Hambúrguer")
    print("3 - Salada")
    print("4 - Suco")
    print("5 - Sobremesa")
    print("0 - Sair")

while True:
    menu()
    opcao = int(input("Escolha uma opção: "))  # aqui pode dar erro se digitar letra

    if opcao == 1:
        print("Você escolheu Pizza 🍕")
    elif opcao == 2:
        print("Você escolheu Hambúrguer 🍔")
    elif opcao == 3:
        print("Você escolheu Salada 🥗")
    elif opcao == 4:
        print("Você escolheu Suco 🥤")
    elif opcao == 5:
        print("Você escolheu Sobremesa 🍨")
    elif opcao == 0:
        print("Saindo do cardápio... Até logo!")
        break
    else:
        print("Opção inexistente. Escolha entre 0 e 5.")
