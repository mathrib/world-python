class Movie():
    def __init__(self, name, yearLaunch, includedPlan, durationMinutes):
        self.name = name
        self.yearLaunch = yearLaunch
        self.includedPlan = includedPlan
        self.totalEvaluation = 0
        self.durationMinutes = durationMinutes
        self.evaluators = 0


    def ficha_tecnica(self):
        print("Dados do filme")
        print(f"Filme: {self.name}")
        print(f"Ano de Lançamento: {self.yearLaunch}")
        print(f"Está no plano? {self.includedPlan}")
        print(f"Duração: {self.durationMinutes} minutos")
        print(f"Total de Avaliadores: {self.evaluators}")

        if self.evaluators > 0:
            media = self.totalEvaluation / self.evaluators
            print(f"Avaliação média do filme: {media:.2f}\n")
        else:
            print("Avaliação média: ainda sem avaliações.\n")

    def evaluate(self, note):
        self.totalEvaluation += note
        self.evaluators += 1

    def average(self):
        if self.evaluators == 0:
            print(f"O filme '{self.name}' ainda não possui avaliações.")
            return
        print(f"Média do filme {self.name}: {self.totalEvaluation / self.evaluators:.2f}")


# Teste
mario = Movie("MARIO", 2023, False, 135)
mario.evaluate(9.5)
mario.evaluate(10)
mario.ficha_tecnica()
mario.average()