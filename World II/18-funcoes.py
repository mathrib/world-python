#criando a função
def welcome():
    print("Hello World")

#chamando a função
welcome()
welcome()
welcome()

def sum():
    #print(5+4)
    return(5+4) #se usar o return, vamos ter que usar o print no final da função
print(sum())


#função para cadastrar um jogo
def cadastrarJogo():
    name = input("Digite o nome do jogo: ")
    yearLaunch = int(input("Digite o ano de lançamento do jogo: "))
    gamePrice = float(input("Digite o preço do jogo: "))
    noteRating = float(input("Digite a note de avaliação do jogo: "))

    print(f"{name} - R${gamePrice}")

#chamando a função
cadastrarJogo()
cadastrarJogo()