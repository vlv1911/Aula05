# Escreva um programa que leia o código de origem de um produto e imprima na tela a região de sua procedência:

print("""
1 - Sul
2 - Norte
3 - Leste
4 - Oeste
5 ou 6 - Nordeste
7 a 9 - Sudeste
10 - Centro-Oeste
11 - Noroeste
""")

codigo = int(input('Informe o código da região: '))

match codigo:
    case 1:
        print('Região Sul')
    case 2:
        print('Região Norte')
    case 3:
        print('Região Leste')
    case 4:
        print('Região Oeste')
    case 5 | 6:
        print('Região Nordeste')
    case 7 | 8 | 9:
        print('Região Sudeste')
    case 10:
        print('Região Centro-Oeste')
    case 11:
        print('Região Noroeste')
    case _:
        print('Produto Importado')