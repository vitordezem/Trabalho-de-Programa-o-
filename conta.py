class Conta:
    TAXA_SAQUE = 2.50
    TAXA_DEPOSITO = 1.00
    TAXA_TRANSFER_PERC = 0.01
    TAXA_TRANSFER_MIN = 2.00

    def __init__(self, numero, nome, senha, saldo_inicial):
        self.numero = numero
        self.nome = nome
        self.senha = senha
        self.saldo = saldo_inicial
        self.historico = [f"Conta criada com saldo R$ {saldo_inicial:.2f}"]

    def consultar_saldo(self):
        return round(self.saldo, 2)

    def sacar(self, valor):
        if self.saldo >= valor + self.TAXA_SAQUE:
            self.saldo -= (valor + self.TAXA_SAQUE)
            self.historico.append(f"Saque R$ {valor:.2f} | Taxa R$ {self.TAXA_SAQUE:.2f}")
            return True
        return False

    def depositar(self, valor):
        if valor > 0:
            self.saldo += (valor - self.TAXA_DEPOSITO)
            self.historico.append(f"Depósito R$ {valor:.2f} | Taxa R$ {self.TAXA_DEPOSITO:.2f}")
            return True
        return False

    def transferir(self, conta_destino, valor):
        taxa = max(valor * self.TAXA_TRANSFER_PERC, self.TAXA_TRANSFER_MIN)

        if self.saldo >= valor + taxa:
            self.saldo -= (valor + taxa)
            conta_destino.saldo += valor

            self.historico.append(
                f"Transferência para {conta_destino.numero} R$ {valor:.2f} | Taxa R$ {taxa:.2f}"
            )
            conta_destino.historico.append(
                f"Recebimento de {self.numero} R$ {valor:.2f}"
            )
            return True
        return False