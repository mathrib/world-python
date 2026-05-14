"""
Exercício 3 — Adivinhe o número
O programa define um número secreto (pode deixar fixo, tipo 42).
O usuário fica tentando adivinhar usando while, e a cada tentativa o programa diz
se o número secreto é maior ou menor.Quando acertar, mostra quantas tentativas foram necessárias.
"""

numero_secreto = 42
escolha = ""
count = 0
while(escolha!=numero_secreto):
    escolha = int(input("Digite um número: "))
    count+=1
    if escolha < numero_secreto:
        print(f"{escolha} é menor que o numero secreto")
    elif escolha > numero_secreto:
        print(f"{escolha} é maior que o numero secreto")
        
print(f"Você acertou o número | Nº de tentativas: {count}")  