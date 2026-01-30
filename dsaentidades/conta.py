#Importa a classe abstrata e o decorador para metodos abstratos
from abc import ABC, abstractmethod
#Importa a classe datetime para registrar data e hora das transações
from datetime import datetime
#Importa exceçao personalizada para saldo insficiente
from dsautilitario.exceptions import SaldoInsuficienteError

class Conta(ABC):
    """
    Classe base abstrata 
    Demonstra Herança e Encapsulamento
    """
    _total_contas = 0
    
    #Metodo para adicionar contas
    def __init__(self, numero: int, cliente):
        
        self._numero = numero
        
        self._cliente = cliente
        
        self._saldo = 0.0
        
        self._historico = []
        
        Conta._total_contas += 1
        
    #Propriedade para acessar o saldo de forma controlada
    @property
    def saldo(self):
        #getter
        return self._saldo

    @classmethod
    def get_total_contas(cls):
        return cls._total_contas

    #metodo para deposito
    def depositar(self, valor: float):
        if valor >0:
            self._saldo += valor
            
            #registro de transação nmo historioco com data e hora
            self._historico.append((datetime.now(), f"Deposito de R${valor:.2f}"))
            print(f"Deposito de R${valor:.2f} realizado com sucesso.")

        else:
            print("valor de deposito invalido")

    #metodo abstrado que deve ser implementado pelas subclasses
    @abstractmethod
    def sacar(self, valor:float):
        pass

    def extrato(self):
        print(f"\n--- Extrato da Conta Nº {self._numero} ---")
        print(f"Cliente: {self._cliente.nome}")
        print(f"Saldo atual: R${self._saldo:.2f}")
        print("Historico de transações: ")

        #caso nao haja transações registradas
        if not self._historico:
            print("Nenhuma transações registrada.")

        #percorre o historico e exibe cada transação
        for data, transacao in self._historico:
            print(f"- {data.strftime('%d/%m/%Y %H:%M:%S')}:{transacao}")
        print('------------------------------------------------\n')

        

#Define subclasse 

class ContaCorrente(Conta):
    #demonstra Poliomrfismo ao sobreescrever o metodo sacar
    def __init__(self, numero: int, cliente, limite: float =500.00):
        super().__init__(numero, cliente)
        self.limite = limite

    def sacar(self,valor: float):
        
        """
        permite saque utilizando o saldo da conta mais o limite do saque especial
        """

        if valor <= 0:
            print("Valor de saque invalido.")
            #retorna nada e interrompe a função
            return

        saldo_disponivel = self._saldo + self.limite

        if valor> saldo_disponivel:
            raise SaldoInsuficienteError(saldo_disponivel, valor, "Saldo Limite insuficiente.")

        self._saldo -= valor

        self._historico.append((datetime.now(), f"Saque de R${valor:.2f}"))
        print(f" Saque de R${valor:.2f} realizado com sucesso.")


        
class ContaPoupanca(Conta):
    def __init__(self, numero: int, cliente):
        super().__init__(numero, cliente)

    def sacar(self, valor: float):
        if valor<= 0:
            print("Valor de saque invalido.")
            return
        if valor > self._saldo:
            raise SaldoInsuficienteError(self._saldo,valor)

        self._saldo -= valor

        self._historico.append((datetime.now(), f"Saque de R${valor:.2f}"))
        print(f"Saque de R${valor:.2f} realizado com sucesso.")

        

