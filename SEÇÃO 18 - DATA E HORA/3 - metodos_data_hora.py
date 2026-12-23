import datetime
import timeit, functools


"""
agora = datetime.datetime.now()
print(agora)
print(type(agora))
print(repr(agora))

hoje = datetime.datetime.today()
print(hoje)
print(type(hoje))
print(repr(hoje))

manutencao = datetime.datetime.combine((datetime.datetime.now() + datetime.timedelta(days=1)), datetime.time())
print(manutencao)
print(type(manutencao))
print(repr(manutencao))

aniversario = input("Qual sua data de nascimento? (dd/nn/yyyy) ")
aniversario = aniversario.split("/")
aniversario = datetime.datetime(year=int(aniversario[2]), month=int(aniversario[1]), day=int(aniversario[0]))

if aniversario.weekday() == 0:
    print("Você nasceu em uma segunda-feira!")
elif aniversario.weekday() == 1:
    print("Você nasceu em uma terça-feira!")
elif aniversario.weekday() == 2:
    print("Você nasceu em uma quarta-feira!")
elif aniversario.weekday() == 3:
    print("Você nasceu em uma quinta-feira!")
elif aniversario.weekday() == 4:
    print("Você nasceu em uma sexta-feira!")
elif aniversario.weekday() == 5:
    print("Você nasceu em um sabado!")
elif aniversario.weekday() == 6:
    print("Você nasceu em um domingo!")

hoje = datetime.datetime.today()
print(hoje)

hoje_formatado = hoje.strftime("%d/%m/%Y")
print(hoje_formatado)
hoje_formatado = hoje.strftime("%d/%m/%y")
print(hoje_formatado)
hoje_formatado = hoje.strftime("%d/%B/%Y")
print(hoje_formatado)
hoje_formatado = hoje.strftime("%d/%b/%Y")
print(hoje_formatado)

hoje_formatado = hoje.strftime("%d de %B  de %Y")
print(hoje_formatado)

def formata_data(data:datetime.datetime) -> str:
    if data.month == 1:
        return f"{data.day} de Janeiro de {data.year}!"
    elif data.month == 2:        
        return f"{data.day} de Fevereiro de {data.year}!"
    elif data.month == 3:        
        return f"{data.day} de Março de {data.year}!"
    elif data.month == 4:        
        return f"{data.day} de Abril de {data.year}!"
    elif data.month == 5:        
        return f"{data.day} de Maio de {data.year}!"
    elif data.month == 6:        
        return f"{data.day} de Junho de {data.year}!"
    elif data.month == 7:        
        return f"{data.day} de Julho de {data.year}!"
    elif data.month == 8:        
        return f"{data.day} de Agosto de {data.year}!"
    elif data.month == 9:        
        return f"{data.day} de Setembro de {data.year}!"
    elif data.month == 10:        
        return f"{data.day} de Outubro de {data.year}!"
    elif data.month == 11:        
        return f"{data.day} de Novembro de {data.year}!"
    elif data.month == 12:        
        return f"{data.day} de Dezembro de {data.year}!"

hoje = datetime.datetime.today()
print(hoje)
print(formata_data(hoje))

nascimento = datetime.datetime.strptime("10/04/2026", "%d/%m/%Y")

print(nascimento)

nascimento = input("Qual sua data de nascimento? (dd/mm/yyyy): ")

nascimento = datetime.datetime.strptime(nascimento, "%d/%m/%Y")

print(nascimento)

almoco = datetime.time(12, 0, 0)
print(almoco)

# Marcando o tempo de execução do nosso código com timeit

# Loop for
tempo = timeit.timeit('"-".join(str(n) for n in range(100))', number=100000)
print(tempo)

# List Comphension
tempo = timeit.timeit('"-".join([str(n) for n in range(100)])', number=100000)
print(tempo)

# Map
tempo = timeit.timeit('"-".join(map(str, range(100)))', number=100000)
print(tempo)
"""

def teste(n):
    soma = 0
    for num in range(n * 200):
        soma = soma + num ** num + 4
    return soma

print(timeit.timeit(functools.partial(teste, 2), number=10000))