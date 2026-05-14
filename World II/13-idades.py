"""
Exercício — Classificador de idade
Peça ao usuário para digitar sua idade e classifique:

Menor de 12 anos → "Criança"
Entre 12 e 17 → "Adolescente"
Entre 18 e 59 → "Adulto"
60 ou mais → "Idoso"
"""

idade = int(input("Digite a sua idade: "))
if idade < 12:
    print("Você é uma criança")
elif idade >= 12 and idade <= 17:
    print("Você é um adolescente")
elif idade >= 18 and idade <= 59:
    print("Você é um adulto")
else:
    print("Voce é um idoso") 