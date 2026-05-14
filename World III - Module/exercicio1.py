"""
Módulo de strings
Escreva um módulo em python para tratar algumas strings e que possua 
as seguintes funcionalidades:

Inverter uma string de trás pra frente.
Retornar apenas letras com índice par.
Retornar apenas letras com índice ímpar.

"""

def stringPar(palavra):
    lista_par = []
    for i in range(len(palavra)):
        if i%2 == 0:
            lista_par.append(palavra[i])
    return lista_par

def stringImpar(palavra):
    lista_impar = []
    for i in range(len(palavra)):
        if i%2 == 1:
            lista_impar.append(palavra[i])
    return lista_impar

def inverterString(palavra):
    return palavra[::-1]
