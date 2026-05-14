#listar valores de 0 a 10 que sejam menor que 4
for i in range(10):
    if i < 4:
        print(i)

listNumber = [i for i in range(10) if i < 4]
print(listNumber)

gamesList = ["Mario Odyssey", "DK Country", "Kirby", "Luigis Mansion"]
newList = [x for x in gamesList if "a" in x]
print(newList)