"""
DESAFIO 1 | Antecessor e Sucessor de um número

Escreva um programa em Python que leia um número e represente o número antecessor e sucessor desse número que foi lido,
utilizando operadores de atribuição.
"""

num1 = int(input("Informe um número: "))
sucessor = num1+1
antecessor = num1-1

print("-" *10)
print("DESAFIO 1 | Antecessor e Sucessor de um número")
print(" ")
print(f"Número escolhido: {num1} \nSucessor: {sucessor} \nAntecessor: {antecessor}")
print(" ")

"""
DESAFIO 2 | Média de 4 notas
Escreva um programa em Python que leia quatro números e calcule a média entre esses números
"""

nota1 = float(input("Digite a primeira nota da sua prova: "))
nota2 = float(input("Digite a segunda nota da sua prova: "))
nota3 = float(input("Digite a terceira nota da sua prova: "))
nota4 = float(input("Digite a quarta nota da sua prova: "))

media = (nota1 + nota2 + nota3 + nota4) / 4

print(f"A média entre as notas {nota1}, {nota2}, {nota3} e {nota4} é {media}")