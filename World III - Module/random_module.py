import random

#1 - selecione o valor aleatorio de uma lista
list1 = [7,6,4,3,2,1]
print(random.choice(list1))

#2- gere um valor aleatorio em um intervalo de valores
r1 = random.randint(5,15)
print(r1)

#3 - selecione um caractere aleatorio de uma string
name = "python"
r2 = random.choice(name)
print(r2)

#4 - selecione mais de um valor aleatorio
print(random.sample(list1, 3))
print(random.sample(name,2))