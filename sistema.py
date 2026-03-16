import os

def limpar_terminal():
  os.system('clear')

def trasferir(valor, contaRecebendo, contaDepositando):
  contaDepositando -= valor
  contaRecebendo += valor
  return contaRecebendo, contaDepositando

def sacar(valor, conta):
  conta -= valor
  return conta

def depositar(valor, contaRecebendo):
  contaRecebendo += valor
  return contaRecebendo

def main():

  conta1 = 1000
  conta2 = 800
  conta3 = 300

  print("\nSeja muito bem vindo ao Banco Master\n")
  conta = input("Qual é o número da sua conta: ")

  limpar_terminal()

  if conta == "1":
    nome = "Cleiton"
    conta = conta1
  elif conta == "2":
    nome = "Roger"
    conta = conta2
  elif conta == "3":
    nome = "Mario"
    conta = conta3

  print("\n")
  print(f"Olá {nome}, sejá muito bem vindo a sua conta! Seu saldo atual é de R${conta},00\n")
  print("Qual função você deseja executar no momento?\n")
  print("1- Trasferir para outra conta\n")
  print("2- Sacar um valor da sua conta\n")
  print("3- Depositar um valor na sua conta\n")
  acao = input("Digite 1,2 ou 3: ")

  if acao == "1":
    limpar_terminal()
    print("Maravilha! Me informe agora o valor a ser trasferido e a conta por favor.")

    valor = int(input("Valor: "))

    conta_deposito = input("Conta: ")

    if conta_deposito == "1":
      conta_deposito = conta1
    elif conta_deposito == "2":
      conta_deposito = conta2
    elif conta_deposito == "3":
      conta_deposito = conta3

    conta_deposito, conta = trasferir(valor, conta_deposito, conta)

    print("\n")
    print("\n Seu depósito foi feito com sucesso!\n")
    print(f"O valor depositado foi de {valor}, deixando o valor da sua conta de R${conta} e da poessoa de {conta_deposito}")




main()
