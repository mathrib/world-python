import csv

name = input("Informe a linguagem que você deseja aprender:\n")
category = input("Qual categoria que a linguagem se encaixa?\n")

with open("courses.csv", "a", encoding="utf-8") as file:
    writer = csv.writer(file, lineterminator='\n')
    writer.writerow([name,category])

