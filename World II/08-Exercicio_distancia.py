"""
Escreva um programa que pergunte a distância que um passageiro deseja percorrer em km.
Calcule o preço da passagem, cobrando R$ 0,50 por km para viagens de até de 200 km,
e R$ 0,35 para viagens mais longas.
"""

distancia = float(input("Digite a distância que o passageiro deseja percorrer (KM): "))
if distancia <= 200:
    preco = 0.50 * distancia
else:
    preco = 0.35 * distancia
print(f"O cliente quer percorrer {distancia} e vai custar R${preco}")