nota_1 = float(input("Digite sua primeira nota: "))
nota_2 = float(input("Digite sua segunda nota: "))
media = (nota_1 + nota_2)/2
if(media>=7.0):
    print(f"Aprovado")
elif(media<7 and media>=5):
    print(f"Recuperação")
else:
    print(f"Reprovado")