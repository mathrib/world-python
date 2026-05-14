"""
Contagem Regressiva
Faça um programa para escrever a contagem regressiva do lançamento de um foguete. 
O programa deve imprimir 10, 9, 8, …, 1, 0 e disparar um “beep”.
"""

import time

print("Iniciando o foguete!")
for i in range(10,-1,-1):
    print(i)
    time.sleep(2)

print("BOOOOM!")


"""
Explicação do for i in range(10,-1,-1):
início → onde começa, no caso 10
fim → onde para, no caso -1 (lembrando que o fim é exclusivo, ou seja, ele para antes de chegar nesse valor, então para no 0)
passo → de quanto em quanto anda, no caso -1 (anda de 1 em 1 para trás)
"""