nameGame = "FIFA"
nameGame2 = "Fifa"
description = """
    O FIFA 23 foi lançado em 30 de setembro de 2022 pela EA Sports e tem um significado histórico: 
    é o 30º e último jogo da franquia FIFA desenvolvida pela EA Sports. 
    Após 29 anos de parceria entre EA e FIFA, os jogos futuros passaram 
    a se chamar EA Sports FC, começando com o EA Sports FC 24.
"""
gameVersion = "23"

#JUNTANDO STRINGS:
fullName = nameGame + " " + gameVersion
print("O jogo", nameGame, gameVersion, "é muito bom")
print(fullName)

#MULTIPLICANDO STRINGS
line = "="
print(line*40)

#PROCURANDO PALAVRAS EM UM TEXTO
print("EA Sports" in description) #VAI RETORNAR TRUE OU FALSE
print("fifa" in description)