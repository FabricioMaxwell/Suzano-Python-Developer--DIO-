

class banco:
    operacao = """
    
Escolhe a operação que deseja?
    Deposito(D)
    Sacar(C)
    Extrato(E)
    Sair(Q)
    ---> """

    def __init__(self):    
        self.saldo_atual = 0.0
        self.limite_saque = 1
        self.valor_depositado = 0.0
        self.valor_saque = 0.0

    def main(self):
        while True:
            opcao = input(banco.operacao).upper()
            
            if opcao == "Q":
                print("Obrigado, volte sempre!")
                break   

            match opcao:
                case "D":
                    self.deposito()
                case "C":
                    self.saque()
                case "E":
                    self.extrato()
                case _:
                    print("Opção invalida! Escolha a opção correta.")   
        

    def deposito(self):
        self.valor_depositado = float(input("Qual o valor deseja depositar? "))
        self.saldo_atual += self.valor_depositado
        print("Valor depositado com sucesso!\n")
        

    def saque(self):
        self.valor_saque = float(input("Qual o valor do Saque? "))

        excedeu_valor_saque = self.valor_saque > 500
        execedeu_saldo = self.valor_saque > self.saldo_atual


        while self.limite_saque <= 3:

            if excedeu_valor_saque:
                print("O valor do saque não pode ser maior que R$500 reais!")
                return

            if execedeu_saldo:
                print("Não será possível sacar o dinheiro por falta de saldo!")
                return
            else:
                print("Saque realizado com sucesso!")
                self.saldo_atual -= self.valor_saque
                self.limite_saque += 1
                return 
        
        print("Só é permitio realizar 3 saques diários!")
        

    def extrato(self):
        print(
f"""-------- Extrato --------
Deposito: R${self.valor_depositado:.2f}
Saque: R$ {self.valor_saque:.2f}

Saldo atual: R$ {self.saldo_atual:.2f}
------------------------------
""") 


    
    

banco = banco()

banco.main()