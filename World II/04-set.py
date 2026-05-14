#set {}
#Não consegue recuparar valores por fatiamentos
#set não permite repetir valores

gameSet = {"Fifa 23", "Star Wars", "Zelda", "Mario Odyssey", "Resident Evil 4"}
print(gameSet)
print(type(gameSet))
print(len(gameSet))#tamanho so set

#true e 1 são considerados os mesmos valores
exampleSet = {"Fifa 23", 1, True}
print(exampleSet)

#adicionar item de um outro set
gameSet.update(exampleSet)
print(gameSet)

#remover um item de um set
gameSet.remove(1)
print(gameSet)