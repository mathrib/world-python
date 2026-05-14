gameList = ["Fifa", "Mario", "God of War", "Red Dead 2", "Uncharted"]
for game in gameList: #o game vai percorrer todos os itens da lista (Estamos iterando os itens de uma lista)
    print(game)

print("")
print("----")

#usando o break, quando a condição for atendida, o loop sera encerrado
for game in gameList:
    if game == "Red Dead 2":
        break #quebra o loop
    print(game)

print("")
print("----")

#Quando a condição for atendida, o loop vai para a proxima interação
for game in gameList:
    if game == "Red Dead 2":
        continue#vai pular a interação e vai para a proxima
    print(game)

for i in range(5):
    print("Hello")

print("")
print("----")


gameName = input("Digite o nome do jogo: ")
gameRating = int(input("Digite quantas avaliações deseja fazer no jogo: "))
soma = 0

for i in range(gameRating):
    nota = float(input("Digite a nota do jogo: "))
    soma += nota
print(f"A media de avaliações do jogo {gameName} é {soma/gameRating:.2f}")

