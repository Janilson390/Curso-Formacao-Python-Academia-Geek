import datetime

"""
hoje = datetime.datetime.now()

aniversario = datetime.datetime(2027, 5, 12, 0)

evento = aniversario - hoje

print(type(evento))

print(repr(evento))

print(evento)

print(f"Faltam {evento.days} dias, {evento // 60 // 60} horas ....")
"""

data_compra = datetime.datetime.now()

print(data_compra)

regra_boleto = datetime.timedelta(days=3)

print(regra_boleto)

vencimento_boleto = data_compra + regra_boleto

print(vencimento_boleto)





