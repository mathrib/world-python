"""
Arquivos Guia:
1 - Opção w - write
2 - Opção a - append
3 - Opção r - read
"""

lista = []
with open("name.txt", "r", encoding="utf-8") as file:
    for line in file:
        lista.append(line.rstrip()) #colocando em uma lista

lista.sort()
for i in lista:
    print(i)
