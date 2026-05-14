#vamos ter uma condição para o programa rodar
gameName = input("Digite o nome do jogo: ")
qtdRating = 0
totalRating = 0
ratting = 0
average = 0

while(ratting != -1):
    ratting = float(input("Digite a nota do jogo: "))
    if(ratting!=-1):
        totalRating += ratting
        qtdRating += 1
        average = totalRating / qtdRating
        
print(f"A média das avaliações do jogo {gameName} é {average:.2f}")