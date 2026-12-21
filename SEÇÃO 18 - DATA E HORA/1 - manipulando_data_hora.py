import datetime

"""
print(dir(datetime))

print(datetime.MAXYEAR)
print(datetime.MINYEAR)

# Data e hora corrente
print(datetime.datetime.now()) # 2026-12-21 11:25:18.863663

# datetime.datetime(2026, 12, 21, 11, 26, 56, 279623)
print(repr(datetime.datetime.now()))

# replace() para fazer ajustes da data/hora
inicio = datetime.datetime.now()

print(inicio)

# Alterar o ano e hora 
inicio = inicio.replace(year=2024, hour=12, minute=0, second=0, microsecond=0)

print(inicio)


evento = datetime.datetime(1988, 4, 25)

print(type(evento))

print(type("25/04/1988"))

print(evento)

nascimento = input("Informe sua data de nascimento (dd/mm/yyy): ")

nascimento = nascimento.split("/")

nascimento = datetime.datetime(int(nascimento[2]), int(nascimento[1]), int(nascimento[0]))

print(nascimento)

print(type(nascimento))
"""

evento = datetime.datetime.now()

print(repr(evento))

print(evento.year)
print(evento.month)
print(evento.day)
print(evento.hour)
print(evento.minute)
print(evento.second)
print(evento.microsecond)