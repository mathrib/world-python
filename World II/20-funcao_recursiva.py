"""
Fatorial de um numero
3 -> 3*2*1
5 -> 5*4*3*2*1
"""
"""
#1) Fatorial de um numero
def fatorial(num):
    if num == 1:
        return 1
    else:
        return (num * fatorial(num-1))

numero = int(input("Digite um número: "))
print(f"O fatorial de numero {numero} é {fatorial(numero)}")

"""

def fatorial(num):
    print(f"Entrei na função com num = {num}")
    if num == 1:
        print("Cheguei no caso base, retornando 1")
        return 1
    else:
        resultado = num * fatorial(num-1)
        print(f"Retornando {num} * fatorial({num-1}) = {resultado}")
        return resultado

fatorial(4)