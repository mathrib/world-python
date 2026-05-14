#Operações Aritiméticas

num1 = int(input("Digite um número:\n"))
num2 = int(input("Digite outro número:\n"))

#Soma:
soma = num1+num2

#Subtração:
sub = num1-num2

#Multiplicação:
mult = num1*num2

#Divisão:
div = num1/num2

#Resto:
resto = num1%num2

#Exponencial:
expo = num1**2

#Divisão inteira:
divInteira = num1//num2

print(" ")
print(f"A soma é {soma} \nA subtração é {sub} \nA Multiplicação é {mult} \nA divisão é {div:.2f} \nO resto é {resto}, \n{num1} elevado a 2 é {expo}")


# Operadores de comparação:

bigger = num1 > num2
smaller = num1 < num2
equal = num1 == num2
different = num1 != num2
bigger_equal = num1 >= num2
smaller_equal = num1 <= num2

print(bigger)
print(smaller)
print(equal)
print(different)

# Atribuição
num1 += 1 #num1 = num1 + 1
num1 -= 1 #num1 = num1 - 1
