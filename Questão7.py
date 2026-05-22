salario = float(input("Informe seu salario atual: "))
tempo_empresa = int(input("Informe, em anos, o tempo que você faz parte da empresa: "))
if (tempo_empresa<2):
    salario += (salario * 0.05)
elif (tempo_empresa>=2 and tempo_empresa<=5):
    salario += (salario * 0.10)
else:
    salario += (salario * 0.15)

print(f"Novo salário: R$ {salario}")