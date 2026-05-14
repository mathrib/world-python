nome = input("Digite o nome do jogo: ")
yearLaunch = int(input("Digite o ano de lançamento do jogo: "))
classification = float(input("Digite a classificação do jogo: "))

if classification >= 8.0:
    print(f"O jogo {nome} é bom!")
elif classification >= 7.0:
    print(f"O jogo {nome} é intermediário")
else:
    print("O jogo é muito ruim")  

num1 = float(input("Digite um número: "))
num2 = float(input("Digite outro número: "))
operation = input("Digite a operação a realizar: (+,-,*,/):\n")

if operation == "+":
    result = num1 + num2
elif operation == "-":
    result = num1 - num2
elif operation == "*":
    result = num1 * num2
elif operation == "/":
    result = num1 / num2
else:
    print("saindo do programa, você digitou uma opção inválida")
    result = 0
print(result)