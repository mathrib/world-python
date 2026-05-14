gameFifa = {
    "name":"Fifa 23",
    "yearLaunch":2022,
    "gamePrice":90.50,
    "classification":8.5,
    "genre":["Esporte", "Familiar"]
}

print(gameFifa)#imprimindo o valor do dicionario
print(type(gameFifa))#imprimindo o tipo do dicionario
print(len(gameFifa))#imprimindo o tamanho do dicionario

#recuperar um elemento de um dicionário:
print(gameFifa['classification'])
print(gameFifa.get('genre'))

#buscar apenas as chaves do dicionario
print(gameFifa.keys())

#busca os valores do dicionarios
print(gameFifa.values())

#buscar chaves e valores do dicionario
print(gameFifa.items())

#adicionar itens em um dicionario
gameFifa["players"] = 2
print(gameFifa)

#atualizar itens do dicionario
gameFifa.update({"players":1})
print(gameFifa)

#remover item do dicionario
gameFifa.pop("players")
print(gameFifa)