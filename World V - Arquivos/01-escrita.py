name = input("Digite seu nome: ")

"""
Arquivos Guia:
1 - Opção w - write
2 - Opção a - append
3 - Opção r - read
"""

#Alternativa 1
# file = open("name.txt", "a")#nome do arquivo, modo do texto
# file.write(f"{name}\n")
# file.close()

#Alternativa 2
with open("name.txt","a") as file:
    file.write(f"{name}\n")