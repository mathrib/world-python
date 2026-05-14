gameList = ["Resident Evil 4", "Star Wars Jedi Survivor", "The Legend of Zelda", "Red Dead 2", "Mario Odyssey"]

#metodo len -> Serve para contar o tamanho da lista
print(len(gameList))

#recuperar um item da lista pelo indice
print(gameList[2])
print(gameList.index("The Legend of Zelda")) #vai retornar o indice que está esse elemento

#adicionar item ao final da lista
gameList.append("Grand Chase") #metodo append
print(gameList)

#ordenar a lista em ordem
gameList.sort() #metodo sort
print(gameList)

#copiar os itens de uma lista para outra
gameList2 = gameList.copy() #metodo copy
gameList2.remove("Star Wars Jedi Survivor") #metodo remove remove o item da lista
print(gameList2)

#limpa a lista toda
gameList.clear() #metodo clear
print(gameList)