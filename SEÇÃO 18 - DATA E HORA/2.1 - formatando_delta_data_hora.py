import datetime


def converter_delta_para_tempo(tempo_total_segundos):
    """
    Converte um total de segundos em uma estrutura legível:
    meses, semanas, dias, horas, minutos e segundos.
    """
    # Constantes de conversão
    SEGUNDOS_POR_MINUTO = 60
    SEGUNDOS_POR_HORA = 3600
    SEGUNDOS_POR_DIA = 86400
    SEGUNDOS_POR_SEMANA = 604800
    
    # Média de segundos em um mês (365.25 dias / 12 meses)
    DIAS_MEDIO_MES = 365.25 / 12
    SEGUNDOS_POR_MES = DIAS_MEDIO_MES * SEGUNDOS_POR_DIA

    # 1. Calcular Meses (usando a média)
    meses = int(tempo_total_segundos // SEGUNDOS_POR_MES)
    resto = tempo_total_segundos % SEGUNDOS_POR_MES

    # 2. Calcular Semanas
    semanas = int(resto // SEGUNDOS_POR_SEMANA)
    resto = resto % SEGUNDOS_POR_SEMANA

    # 3. Calcular Dias
    dias = int(resto // SEGUNDOS_POR_DIA)
    resto = resto % SEGUNDOS_POR_DIA

    # 4. Calcular Horas
    horas = int(resto // SEGUNDOS_POR_HORA)
    resto = resto % SEGUNDOS_POR_HORA

    # 5. Calcular Minutos
    minutos = int(resto // SEGUNDOS_POR_MINUTO)
    
    # 6. Segundos restantes (pode ser float se a entrada for float)
    segundos = resto % SEGUNDOS_POR_MINUTO

    return {
        "meses": meses,
        "semanas": semanas,
        "dias": dias,
        "horas": horas,
        "minutos": minutos,
        "segundos": segundos
    }

hoje = datetime.datetime.now()

aniversario = datetime.datetime(2027, 5, 12, 0)

evento = aniversario - hoje

print(type(evento))

print(repr(evento))

evento = converter_delta_para_tempo(evento.total_seconds())

print(evento)

print(f"""Faltam {evento["meses"]} mes(es), {evento["semanas"]} semana(s), {evento["dias"]} dia(s), {evento["horas"]} hora(s), {evento["minutos"]} minutos(s), {int(evento["segundos"])} segundo(s) para esse grande dia!""")