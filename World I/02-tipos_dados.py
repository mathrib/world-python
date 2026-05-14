# variável é um valor de referência na memoria que você vai salvar na execução do programa
# string é um tipo de dado que represanta um texto (str)
# int é um tipo de dado que representa um número inteiro (int)
# float é um tipo de dado que representa um número decimal (float)
# boolean é um tipo de dado que representa um valor lógico (true e false) (bool)

#declarando variáveis:
nome = "Matheus"
idade = 20
altura = 1.80


#imprimindo os tipos das variáveis, usando o comando type:
print(nome, "é do tipo:", type(nome))
print(idade, "é do tipo:", type(idade))
print(altura, "é do tipo:", type(altura))
print("\n")

nameGame = "Resident Evil 3"
yearLaunch = 1999
gamePrice = 350.90
planInclude = False

print(nameGame, "é do tipo:", type(nameGame))
print(yearLaunch, "é do tipo:", type(yearLaunch))
print(gamePrice, "é do tipo:", type(gamePrice))
print(planInclude, "é do tipo:", type(planInclude))

#perceba que não declaramos o tipo de dado da variável, o python já infere o tipo de dado da variável automaticamente, chamamos isso de tipagem dinâmica.


# Os prints mais comuns são:
print(f"meu nome é {nome} e eu tenho {idade} anos de idade e minha altura é de {altura} metros")
print("meu nome é", nome, "e eu tenho", idade, "anos de idade e minha altura é de", altura, "metros")
print("meu nome é {0} e eu tenho {1} anos de idade e minha altura é de {2} metros".format(nome, idade, altura))