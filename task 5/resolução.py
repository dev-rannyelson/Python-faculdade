#Escreva um algoritmo Python que realize o cálculo do Imposto de Renda a ser pago.
#calculada sobre a renda anual com um desconto de 2% para cada dependente do contribuinte. O
#contribuinte com uma renda líquida de até R$ 2.000,00 não paga imposto. Para aqueles que
#possuem renda líquida entre R$ 2.000,00 e R$ 5.000,00 o imposto é de 5% sobre o valor da renda
#líquida; e para rendas líquidas de R$ 5.000,00 até R$ 10.000,00 é de 10%. Rendas superiores a R$
#10.000,00 pagam 15% de imposto.
renda_bruta = float(input('Escreva aqui sua renda bruta anual em R$ '))
dependentes = int(input('Escreva aqui o numero de dependendentes '))
renda_liquida = renda_bruta - (renda_bruta * 0.02 * dependentes)
if renda_liquida <= 2000:
    print(f'Sua renda liquida total é de {renda_liquida}R$ totalmente isenta de impostos.')
elif renda_liquida >= 2000 <= 5000:
    imposto = renda_liquida - (renda_liquida * 0.05)
    print(f'Sua renda liquida é de {imposto}R$ contendo 2% de impostos.')
    print(f'Você ganha {renda_liquida}R$ sem os impostos incluidos')
elif renda_liquida >= 5000 <= 10000:
    imposto = renda_liquida - (renda_liquida * 0.10)
    print(f'Sua renda liquida é de {imposto}R$ contendo 10% de impostos.')
    print(f'Você ganha {renda_liquida}R$ sem os impostos incluidos')
else:
    impostos = renda_liquida - (renda_liquida * 0.15)
    print(f'Sua renda liquida é de {impostos}R$ contendo 15% de impostos porque tu ganha de mais.')
    print(f'Você ganha {renda_liquida}R$ sem os impostos incluidos')
