nameGame = input("Qual é o nome do jogo?\n ") 
yearLaunch = int(input("Qual é o ano de lançamento do jogo?\n ")) 
gamePrice = float(input("Qual é o preço do jogo?\n ")) 

print(f"O nome do jogo que eu quero comprar é {nameGame} e ele foi lançado em {yearLaunch} e custa R$ {gamePrice:.2f}")

print("")

#podemos concatenar assim:
print("Nome do jogo:", nameGame)
print("Ano de Lançamento:", yearLaunch)
print("Preço do jogo:", gamePrice)

print(" ")

print(f"Nome do jogo: {nameGame} \nAno de Lançamento: {yearLaunch} \nPreço R$: {gamePrice}")