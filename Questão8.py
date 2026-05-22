peso = float(input("Informe seu peso: "))
altura = float(input("Informe sua altura "))
imc = peso/altura**2
if(imc<18.5):
    print(f"Você está: Abaixo do peso ideal com IMC = {imc}")
elif(imc>=18.5 and imc<=24.9):
    print(f"Você está: No peso Ideal com IMC = {imc}")
else:
    print(f"Você está: Com sobrepeso com IMC = {imc}")