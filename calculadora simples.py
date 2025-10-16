print("Bem vindo a calculadora")
num1 = float(input("Digite o primeiro número: "))
num2 = float(input("Digite o segundo número: "))


operacao = input("Escolha a operação ('soma' ou 'subtracao'): ").lower()


if operacao == 'soma':
    resultado = num1 + num2
    print(f"\nResultado da SOMA: {num1} + {num2} = {resultado}")

elif operacao == 'subtracao':
    resultado = num1 - num2
    print(f"\nResultado da SUBTRAÇÃO: {num1} - {num2} = {resultado}")

else:
    print("\nOperação inválida. Por favor, escolha 'soma' ou 'subtracao'.")