# o comando input é usado para receber um valor do usuário e armazenar em uma variável

nameGame = input("Qual é o nome do jogo?\n ") #o input ele vai retornar sempre em string
yearLaunch = int(input("Qual é o ano de lançamento do jogo?\n ")) #convertemos em inteiro usando o int
gamePrice = float(input("Qual é o preço do jogo?\n ")) #convertemos em ponto flutuante

print(f"O jogo {nameGame} foi lançado em {yearLaunch} e custa {gamePrice} reais")
