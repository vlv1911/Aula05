# Match Case

print('''
[1] - Marketing
[2] - Financeiro
[3 a 5] - Adm
[6 a 9] - TI
[10] - Serviços Gerais
''')

codigo = int(input('Informe o código de acesso: '))

match codigo:
    case 1:
        print('Marketing')
    case 2:
        print('Financeiro')
    case 3 | 4 | 5:
        print('Adm')
    case 6 | 7 | 8 | 9:
        print('TI')
    case 10:
        print('Serviços Gerais')
    case _:
        print('Opção não encontrada')
