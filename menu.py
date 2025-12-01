def menu_principal(banco):
    while True:
        print("\n1 - Criar conta  2 - Login  3 - Listar usuários  4 - Encerrar")
        esc = input("Escolha: ")

        if esc == "1":
            nome = input("Nome completo: ")
            senha = input("Senha: ")
            saldo = float(input("Saldo inicial: R$ "))
            conta = banco.criar_conta(nome, senha, saldo)
            print("Conta criada com sucesso! Número:", conta.numero)

        elif esc == "2":
            num = input("Número da conta: ")
            senha = input("Senha: ")
            conta = banco.buscar_conta(num)

            if conta and conta.senha == senha:
                print("Acesso liberado. Bem-vindo(a),", conta.nome)
                menu_conta(conta, banco)
            else:
                print("Dados incorretos.")

        elif esc == "3":
            print("=== Usuários ===")
            print("Número | Nome                       | Saldo")
            print("-------------------------------------------")
            for c in banco.listar_usuarios():
                print(f"{str(c.numero).ljust(6)} | {c.nome[:25].ljust(25)} | R$ {c.saldo:.2f}")

        elif esc == "4":
            print("Sistema finalizado.")
            break

        else:
            print("Opção inválida.")


def menu_conta(conta, banco):
    while True:
        print("\n1-Saldo 2-Sacar 3-Depositar 4-Transferir 5-Extrato 0-Sair")
        op = input("Escolha: ")

        if op == "1":
            print("Saldo: R$", conta.consultar_saldo())

        elif op == "2":
            v = float(input("Valor do saque: R$ "))
            if conta.sacar(v): print("Saque realizado.")
            else: print("Saldo insuficiente.")

        elif op == "3":
            v = float(input("Valor do depósito: R$ "))
            if conta.depositar(v): print("Depósito realizado.")
            else: print("Valor inválido.")

        elif op == "4":
            dest = banco.buscar_conta(input("Conta destino: "))
            v = float(input("Valor: R$ "))
            if dest and conta.transferir(dest, v): print("Transferência realizada.")
            else: print("Erro na transferência.")

        elif op == "5":
            print("=== Extrato ===")
            for m in conta.historico: print(m)

        elif op == "0":
            break

        else:
            print("Inválido.")