"""
Lendo n linhas de um arquivo
Escreva um programa Python para ler as primeiras n linhas
de um arquivo.

O nome do arquivo e a quantidade de linhas devem ser
passadas via parâmetro na função.
"""

def arquivo(nameArquivo,nLinhas):
    count = 0
    with open(nameArquivo,"r",encoding="utf-8") as file:
        for line in file:
            count+=1
            if count <= nLinhas:
                print(line.rstrip())
            else:
                break
arquivo("name.txt",3)