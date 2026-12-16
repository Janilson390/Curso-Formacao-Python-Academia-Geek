"""
# Dá pra trabalhar, mas é custoso
with open("SEÇÃO 17 - ARQUIVOS CSV\\lutadores.csv") as arq:
    dados = arq.read()
    print(dados.split(';')[2:])
"""

from csv import reader, DictReader

with open("SEÇÃO 17 - ARQUIVOS CSV\\lutadores.csv") as arq:
    dados = reader(arq, delimiter=';')
    next(dados) # Pular o cabeçalho. Ele é como um iterator, por isso o next
    # print(type(dados))
    for dado in dados:
        #print(dado)
        print(f"Nome: {dado[0]}, Origem: {dado[1]}, Altura: {dado[2]}")

with open("SEÇÃO 17 - ARQUIVOS CSV\\lutadores.csv") as arq:
    dados = DictReader(arq, delimiter=";")
    print(type(dados))
    for dado in dados:
        #print(dado)
        print(f"Nome: {dado['NOME']}, Origem: {dado['PAIS']}, Altura: {dado['ALTURA']}")
