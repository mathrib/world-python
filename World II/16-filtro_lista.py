"""
Exercício — Filtro de lista
Crie uma lista com pelo menos 8 números misturados (positivos e negativos).
Usando list comprehension, gere duas novas listas: uma só com os positivos
e outra só com os negativos. Imprima as três listas.
"""

lista = [1,2,3,4,-8,-9,-10,6]
listaPositiva = [i for i in lista if i > 0]
listaNegativa = [i for i in lista if i < 0]
print(listaPositiva)
print(listaNegativa)