class Movie:
    plataform = "OneBitFilmes"
    def __init__(self, name, yearLaunch, includedPlan, note, durationMinutes):
        self.name = name
        self.yearLaunch = yearLaunch
        self.includedPlan = includedPlan
        self.note = note
        self.durationMinutes = durationMinutes

    def __str__(self):
        return f"Filme: {self.name}"
    
    def ficha_tecnica(self):
        print("Dados do filme")
        print(f"Plataforma: {Movie.plataform}") #variavel de classe
        print(f"File: {self.name}")
        print(f"Ano de Lançamento: {self.yearLaunch}")
        print(f"Está no plano? {self.includedPlan}")
        print(f"Avaliação do filme: {self.note}")
        print(f"Duração: {self.durationMinutes}\n")

mario = Movie("Super Mario", 2023, False, 5.0, 125)
top_gun = Movie("Top Gun Maverik", 2022, True, 4.8, 130)

mario.ficha_tecnica()

Movie.plataform = "OneBitCode PRO"
top_gun.ficha_tecnica()
