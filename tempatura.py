
temperatura = float(input("Digite a temperatura: "))

if temperatura >= 30.0:
    classificacao = "Quente "
elif temperatura <= 15.0:
    classificacao = "Fria "
else:
    classificacao = "Agradável "

print(f"A temperatura atual é de {temperatura}°C.")
print(f"A classificação do clima é: {classificacao}")

