import pprint

gamesDict = {
    "Resident Evil 4":{
        "yearLaunch":2023,
        "classification": 9.8,
        "genre": ["ação", "aventura"]
    },
    "Mario Odyssey":{
        "yearLaunch":2017,
        "classification": 10.0,
        "genre": ["3d", "aventura"]
    },
    "Donkey Kong Country":{
        "yearLaunch":1995,
        "classification": 9.5,
        "genre": ["plataforma", "aventura"]
    }
}

print(gamesDict)
pp = pprint.PrettyPrinter(depth=4)
pp.pprint(gamesDict)

#buscar informações
print(gamesDict["Mario Odyssey"]["genre"])

#adicionar novo item
gamesDict["Mario Odyssey"]["players"] = 1
print(gamesDict)
print("")
#excluir um dicionario
del gamesDict["Resident Evil 4"]
print(gamesDict)