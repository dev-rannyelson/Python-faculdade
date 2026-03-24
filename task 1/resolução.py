#Escreva um algorítmo em python que leia dois valores inteiros e apresente o maior dos valores lidos
valor1 = int(input('Escreva o primeiro valor. '))
valor2 = int(input('Escreva o segundo valor. '))
if valor1 > valor2:
    maior = valor1
    print('o maior valor entre {} e {} é {} '.format(valor1,valor2,maior))
elif valor2 > valor1:
    maior = valor2
    print('o maior valor entre {} e {} é {} '.format(valor1,valor2,maior))
elif valor1 == valor2:
    print('Os dois numeros são iguais. ')