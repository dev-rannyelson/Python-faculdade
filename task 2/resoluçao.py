#Escreva um algorítmo em python que leia dois valores inteiros e apresente o menor dos valores lidos
valor1 = int(input('Escreva o primeiro valor. '))
valor2 = int(input('Escreva o segundo valor. '))
if valor1 < valor2:
    menor = valor1
    print('o menor valor entre {} e {} é {} '.format(valor1,valor2,menor))
elif valor2 < valor1:
    menor = valor2
    print('o menor valor entre {} e {} é {} '.format(valor1,valor2,menor))
elif valor1 == valor2:
    print('Os dois numeros são iguais. ')