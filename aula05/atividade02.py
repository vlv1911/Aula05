# Verificar se o número é positivo ou negativo:

numero = float(input('Insira um número para verificação: '))

match numero:

    case numero if numero < 0:
        print('Número negativo')
    case numero if numero > 0:
        print('Número positivo')
    case _:
        print('0')