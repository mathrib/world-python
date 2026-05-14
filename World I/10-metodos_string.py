nameGame2 = "Fifa"
description = """
    O FIFA 23 foi lançado em 30 de setembro de 2022 pela EA Sports e tem um significado histórico: 
    é o 30º e último jogo da franquia FIFA desenvolvida pela EA Sports. 
    Após 29 anos de parceria entre EA e FIFA, os jogos futuros passaram 
    a se chamar EA Sports FC, começando com o EA Sports FC 24.
"""

print(nameGame2.upper())#retorna em maiusculo
print(nameGame2.lower())#retorna em minusculo
print(nameGame2.title())#apenas a primeira letra em maiuscula
print(nameGame2.capitalize())#apenas a primeira letra em maiuscula
print(nameGame2.find("a"))#retorna a posição de um determinado caractere
print(description.count("a"))#vamos contar quantos a tem nessa string
print(description.replace("FIFA", "PES"))#Substituir palavras em uma string
print(description.split(",")) #quebra a string em partes menores