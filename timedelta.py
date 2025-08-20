from datetime import datetime, timedelta

tipo_carro = "G" # P, M, G
tempo_pequeno = 30
tempo_medio = 45
tempo_grande = 60
data_atual = datetime.now()

if tipo_carro == "P":
    data_estimada = data_atual + timedelta(minutes=tempo_pequeno)
    print(f"O carro chegou: {data_atual.strftime("%d/%m/%Y %H:%M")} e ficará pronto às {data_estimada.strftime("%d/%m/%Y %H:%M")}")
elif tipo_carro == "M":
    data_estimada = data_atual + timedelta(minutes=tempo_medio)
    print(f"O carro chegou: {data_atual.strftime("%d/%m/%Y %H:%M")} e ficará pronto às {data_estimada.strftime("%d/%m/%Y %H:%M")}")
else:
    data_estimada = data_atual + timedelta(minutes=tempo_grande)
    print(f"O carro chegou: {data_atual.strftime("%d/%m/%Y %H:%M")} e ficará pronto às {data_estimada.strftime("%d/%m/%Y %H:%M")}")

# .strftime("%d/%m/%Y %H:%M") converte para data/hora ptbr