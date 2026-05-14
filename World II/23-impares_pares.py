"""
Lista números pares e ímpares de uma lista
Escreva uma função Python para imprimir os números pares e ímpares em duas listas separadas para cada uma.
"""

def listasNumeros():
    lista = [1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,53,45,18,62,]
    listaPar = []
    listaImpar = []
    for i in lista:
        if i % 2 == 0:
            listaPar.append(i)
        elif i % 2 != 0:
            listaImpar.append(i)
    print(f"Lista Par: {listaPar} \nLista Impar: {listaImpar}")
    
listasNumeros()


def check_numbers(numbers):
    pairs = []
    odd = []
    for number in numbers:
        if number%2==0:
            pairs.append(number)
        else:
            odd.append(number)
    return pairs, odd

print(check_numbers([1,2,3,4,5,6,7,8,9,10]))