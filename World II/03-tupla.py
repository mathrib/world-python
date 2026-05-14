#Tupla não possibilita adiconar valores na tupla
#tupla não possibilita remover valores
#tupla não possiblita ordenar valores na tupla

gamesTuple = ("Fifa 23", "Red Dead 2", "Star Wars", "Mario Odyssey", "The Legend of Zelda")
print(gamesTuple)
print(type(gamesTuple))

print(gamesTuple[0:]) #buscar todos os elementos da tupla
print(gamesTuple[:2]) #buscar os dois priemiros itens da tupla
print(gamesTuple[-1]) #buscar o ultimo elemento da tupla
print(gamesTuple[1:4]) #indice 1 até o indice 3
print(gamesTuple.index("Mario Odyssey")) #pegar em qual indice esta esse valor
