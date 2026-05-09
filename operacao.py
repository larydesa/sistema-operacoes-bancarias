balance = 0.0

while True:
  print("---- BANCO LARISSA ----")
  print("[1] Depositar")
  print("[2] Ver saldo")
  print("[3] Sacar")
  print("[4] Sair")

  option = int(input("Escolha uma operação: "))

  if option == 1:
    amount = float(input("Digite o valor do depósito: "))
    balance += amount
    print("\033[32mDepósito realizado com sucesso!\033[m")
  elif option == 2:
    print("Seu saldo atual é R$ {:.3f}".format(balance))
  elif option == 3:
    amount = float(input("Digite o valor do saque: "))
    if amount <= balance:
      balance -= amount
      print("\033[32mSaque realizado com sucesso!\033[m")
    else:
      print("\033[31mERRO: Saldo insuficiente.\033[m")
  elif option == 4:
    print("\033[34mEncerrando sistema... Até logo!\033[m")
  else:
    print("\033[31mOpção inválida. Tente novamente!\033[m")
