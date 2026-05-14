"""
Conta letras maiúsculas e minúsculas
Escreva uma função Python que receba uma string e conte o número de letras maiúsculas e minúsculas desta string.
"""

def string():
    maiuscula = 0
    minuscula = 0
    palavra = input("Digite uma palavra: ")
    for i in palavra:
        if i.isupper():
            maiuscula += 1
        elif i.islower():
            minuscula += 1
    return(f"Qtd letras maiuscula: {maiuscula} \nQtd letras minuscula: {minuscula}")

print(string())