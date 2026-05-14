"""
Escreva um programa em Python que gera um número aleatório para que
o usuário tente acertar o número. Algumas sugestões para o programa:

Utilizar um laço de repetição para que o programa execute 
até que o usuário informe um número referente a opção para
sair do programa.

Utilizar o módulo random para gerar valores aleatórios dentro de um intervalo.
Ex: 1 a 10.

Lê o número que o usuário digitar via input e comparar se é o mesmo número
que o programa sorteou.
"""

import random

secret_number = random.randint(1,10)
print(secret_number)
done = False
while not done:
    print("===jogo de adivinhação do python===\n")
    print("Eu estou pensando em um número entre 1 e 10")
    print("Escolha um número:\n")
    escolha = int(input("> "))
    if escolha == secret_number:
        done = True
    else:
        print("Errouuuuu!")
        done = False
print("Voce acertou")