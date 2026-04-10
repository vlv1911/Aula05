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


# Verifica faixa etária:
        
idade = int(input('Infome a idade: '))

match idade:
    case idade if 0 <= idade < 12:
        print('Criança')
    case idade if 12 <= idade < 18:
        print ('Adolescente')
    case idade if idade >= 18:
        print('Adulto')
    case idade if idade > 120:
        print('Rainha Elizabeth')
    case _:
        print('Idade inválida')



# Escolha a forma de pagamento:
        
valor = float(input('Informe o valor da venda: '))
    
print("""
ESCOLHA A FORMA DE PAGAMENTO:
1 - Pix (12% de desconto)
2 - Débito (8% de desconto)
3 - Crédito (5% de desconto)
4 - Dinheiro (15% de desconto)
""")

opcao = int(input('Escolha a forma de pagamento: '))

desconto = 0

match opcao:
    case 1:
        desconto = valor * 0.12
        print('\n---Pagamento no Pix---')
    case 2:
        desconto = valor * 0.08
        print('\n---Pagamento no Débito---')
    case 3:
        desconto = valor * 0.05
        print('\n---Pagamento no Crédito---')
    case 4:
        desconto = valor * 0.15
        print('\n---Pagamento no Dinheiro---')
    case _:
        print('Opção inválida')

if desconto != 0:
    valor_final = valor - desconto
    print(f'Valor sem desconto: {valor}')
    print(f'Valor do desconto: {desconto}')
    print(f'Valor com desconto: {valor_final}')
else:
    print('Escolha outra opção')

