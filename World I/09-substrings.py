# slice ou fatiamento, vamos criar uma string a partir de outra
# string[inicio:fim:passo] - indice começa na posição 0 e o indice final com -1

gameName = "Fifa 23"

#1- Busque toda string a partir da primeira posição
print(gameName[0:])

#2- Busque toda string até a última posição
print(gameName[:7])

#3- Busque toda string da terceira e ultima posição
print(gameName[2:])

#4 - utilizando o passo (incremento), vamos buscar toda a string pulando de 2 em 2
print(gameName[::2])

#5 - Busque todos os impares
print(gameName[1::2])

#6 - Inverter uma string
print(gameName[::-1])