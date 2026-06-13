# Definimos o saldo inicial do cliente FORA do while para ele não resetar a cada rodada
valor_inicial = 1000

# Inicia um loop infinito para o menu ficar aparecendo na tela até o usuário decidir sair
while True:

    # Exibe o menu principal com os espaçamentos (\n) que você colocou
    print("\n=====BANCO-PYTHON=====\n")
    print("1 - ver saldo")
    print("2 - sacar saldo")
    print("3 - sair")

    # Recebe a escolha do usuário e transforma em número inteiro (int)
    opcao = int(input("Digite o que deseja fazer:"))

    # CASO 1: Se o usuário quiser ver o saldo
    if opcao == 1:
        print("\n=====BANCO-PYTHON=====\n")
        print(f"O valor é de {valor_inicial}")
    
    # CASO 2: Se o usuário quiser fazer um saque
    elif opcao == 2:
        # Pergunta o valor que ele deseja retirar
        valor_de_saque = int(input("Digite o valor de saque: "))   
        
        # Sua trava de segurança: se o saldo for menor que o saque solicitado, barra a operação
        if valor_inicial < valor_de_saque:
            print("Saldo insuficiente")
        # Se ele tiver dinheiro suficiente, faz a subtração e atualiza o saldo
        else:
            valor_inicial = valor_inicial - valor_de_saque
            print(f"O valor atual agora é {valor_inicial}")
            print(f"O valor de {valor_de_saque} foi descontado")

    # CASO 3: Se o usuário escolher sair, o 'break' quebra o 'while True' e encerra o programa
    elif opcao == 3:
        print("Saindo do sistema... Até logo!")
        break

    # CASO EXEMPLAR: Se o usuário digitar qualquer número que não seja 1, 2 ou 3
    else:
        print("por favor, digite um numero valido")
