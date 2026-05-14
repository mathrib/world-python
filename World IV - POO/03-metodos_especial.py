#metodo construtor
class Movie:
    def __init__(self, name, yearLaunch, includedPlan, note, durationMinutes): #metodo construtor | self vai se referir aos atributos
        self.name = name
        self.yearLaunch = yearLaunch
        self.includedPlan = includedPlan
        self.note = note
        self.durationMinutes = durationMinutes
    def __str__(self): #metodo str 
        return f"Filme: {self.name}" #sobreescrever


    
movie = Movie("Panico", 2025, False, 7.0, 130)
print(movie)
print(f"Nome do filme: {movie.name} \nAno de Lançamento: {movie.yearLaunch}")

#metodos especial, str
print(movie)