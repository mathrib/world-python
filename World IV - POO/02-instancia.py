class Movie:
    name = ""
    yearLaunch = 0
    includedPlan = False
    note = 0
    durationMinutes = 0

#Primeiro Filme
movie = Movie()
print(movie)
# Vai retornar um objeto -> <__main__.Movie object at 0x00000236ED6CE890>
#Agora que eu tenho um objeto, eu posso passar as informações de um atributo da minha classe

movie.name = "Panico 7"
movie.yearLaunch = 2026
movie.includedPlan = False
movie.note = 7.0
movie.durationMinutes = 130
print("Dados do Filme: ")
print(f"Nome do filme: {movie.name} \nAno de Lançamento: {movie.yearLaunch}")