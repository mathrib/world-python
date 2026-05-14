"""
Exercício — Tabuada personalizada
Peça um número ao usuário e imprima a tabuada dele de 1 a 10 usando for.
O resultado deve ficar assim:
3 x 1 = 3
3 x 2 = 6
3 x 3 = 9
...
"""

num = int(input("Digite um número: "))
for i in range(1,11):
    print(f"{num} X {i} = {num*i}")
