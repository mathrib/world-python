#1- uma função que recebe 2 argumentos:
def full_name(fname, lname):
    print(f"Nome completo: {fname} {lname}")

full_name("Matheus", "Ribeiro")

#2 - uma função que some dois numeros:
def soma(a,b):
    return a+b
print(soma(5,9))

#3 - argumentos default
def adderss(country="Brasil"):
    print(f"eu moro no {country}")
adderss()
adderss("Espanha")

#4 - Avaliação de jogo:
def rating_game(qtdRating):
    game_name = input("Digite o nome do jogo: ")
    soma = 0
    for i in range(qtdRating):
        note = float(input("Digite a nota do jogo: "))
        soma += note
    print(f"A media de avaliação do jogo {game_name} é {soma/qtdRating}")
rating_game(2)