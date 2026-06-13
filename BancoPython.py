valor_inicial = 1000

while True:

    print("\n=====BANCO-PYTHON=====\n")
    print("1 - ver saldo")
    print("2 - sacar saldo")
    print("3 - sair")

    opcao = int(input("Digite o que deseja fazer:"))

    if opcao == 1:
        print("\n=====BANCO-PYTHON=====\n")
        print(f"O valor é de {valor_inicial}")
    
    elif opcao == 2:
        valor_de_saque = int(input("Digite o valor de saque: "))   
        valor_inicial = valor_inicial - valor_de_saque
        
        
        print("\n=====BANCO-PYTHON=====\n")
        print(f"O valor agora esta de: {valor_inicial}")

    elif opcao == 3:
        break

    else:
        print("por favor, digite um numero valido")
