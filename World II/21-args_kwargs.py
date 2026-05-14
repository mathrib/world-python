"""
*args -> dinamico | utilizamos quando não temos certeza de quantos argumentos queremos em um função, os argumentos são passados como uma tupla
**kwargs -> além dos valores podemos passar as respectivas chaves para cada argumento, os argumentos são passados como um dicionario
"""

def soma(*num):
    soma_total = 0
    for n in num:
        soma_total+=n
    print(f"A soma é {soma_total}")
soma(7)
soma(7,9)

def cursos(**data):
    for key, value in data.items():
        print(f"{key} - {value}")
cursos(name="python", categoria="backend", level="iniciante")