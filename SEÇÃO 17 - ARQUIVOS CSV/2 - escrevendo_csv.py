"""
# Escrevendo com o writer
from csv import writer

with open("SEÇÃO 17 - ARQUIVOS CSV\\filmes.csv", "w") as arquivo:
    escritor_csv = writer(arquivo)
    filme = None
    escritor_csv.writerow(["Titulo", "Genero", "Duracao"])
    while filme != "sair":
        filme = input("Informe o nome do filme: ")
        if filme != "sair":
            genero = input("Informe o genero: ")
            duracao = input("Informe a duracao: ")
            escritor_csv.writerow([filme, genero, duracao])
"""

# Escrevendo com o DictWriter
from csv import DictWriter

with open("SEÇÃO 17 - ARQUIVOS CSV\\filmes.csv", "w") as arquivo:
    escritor_csv = DictWriter(arquivo, fieldnames=["Titulo", "Genero", "Duracao"], delimiter=";")
    escritor_csv.writeheader()
    filme = None
    while filme != "sair":
        filme = input("Informe o nome do filme: ")
        if filme != "sair":
            genero = input("Informe o genero: ")
            duracao = input("Informe a duracao: ")
            escritor_csv.writerow({"Titulo":filme, "Genero":genero, "Duracao":duracao})
