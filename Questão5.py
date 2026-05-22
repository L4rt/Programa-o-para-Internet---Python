temperatura_caldeira = int(input("Inoforme a temperatura atual de sua caldeira: "))
if (temperatura_caldeira<100):
    print(f"A temperatura de sua caldeira está: Baixa.")
elif (temperatura_caldeira>=100 and temperatura_caldeira<=150):
    print(f"A temperatura de sua caldeira está: Normal.")
else:
    print(f"A temperaturad de sua caldeira está: Alerta: Temperatura Alta")