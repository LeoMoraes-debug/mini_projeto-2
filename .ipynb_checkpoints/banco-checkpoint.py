from dsaentidades.cliente import Cliente
from dsaentidades.conta import Conta, ContaCorrente, ContaPoupanca
from dsautilitarios.exceptions import ContaInexistenteError

class Banco:
    

    """
    Classe que gerencia as operações do banco.
    Demonstra composição
    """
    def __init__(self, nome: str):
        self.nome = nome
        
        #dicionario de cliente (chave: valor cpf : objeto cliente)
        self._clientes = {}
        
        #dicionario de contas( numero da conta: obejto conta
        self._contas = {}

    def adicionar_cliente(self,nome: str, cpf: str) -> Cliente:
        if cpf in self._clientes:
            print("Erro: Cliente com este cpf ja cadastrado.")
            return self._clientes[cpf]

        novo_cliente = Cliente(nome, cpf)
        
        self._clientes[cpf] = novo_cliente

        print(f"Cliente {nome} adicionado com sucesso!")

        return novo_cliente

    def criar_conta(self, cliente: Cliente, tipo: str) -> Conta:
        numero_conta =  Conta.get_total_contas() + 1
        if tipo.lower() == 'corrente':
            nova_conta = ContaCorrente(numero_conta, cliente)

        elif tipo.lower() == 'poupanca':
            nova_conta = ContaPoupanca(numero_conta, cliente)

        else:
            print("Tipo de conta invalido. Escolha 'corrente' ou poupanaca'.")
        
        #adiciona conta ao dicionario de contas
        self._contas[numero_conta] = nova_conta

        cliente.adicionar_conta(nova_conta)
        print(f"Conta {tipo} nº {numero_conta} criada para o cliente {cliente.nome}.")

        return 
    
        #busca uma conta pelo numero 
    
    def buscar_conta( self, numero_conta: int) -> Conta:
        
        #tenta recuperar a conta do dicionario
        conta = self._contas.get(numero_conta)

        #se nao encontar
        if not conta:
            
            raise ContaInexistenteError(numero_conta)
        return conta


    