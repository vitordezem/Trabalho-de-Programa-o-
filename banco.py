from conta import Conta

class Banco:
    def __init__(self):
        self.contas = []
        self.proximo_numero = 1001

    def criar_conta(self, nome, senha, saldo_inicial):
        conta = Conta(self.proximo_numero, nome, senha, saldo_inicial)
        self.contas.append(conta)
        self.proximo_numero += 1
        return conta

    def buscar_conta(self, numero):
        for c in self.contas:
            if str(c.numero) == str(numero):
                return c
        return None

    def listar_usuarios(self):
        return self.contas