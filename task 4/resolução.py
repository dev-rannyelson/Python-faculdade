#screva um algoritmo Python que leia 2 valores inteiros a e b e os apresente
#com a mensagem "são múltiplos" ou "não são múltiplos".
valor1 = int(input('Escreva o valor A '))
valor2 = int(input('escreva o valor B '))
if valor1 % valor2 == 0 or valor2 % valor1 == 0:
    print('os numeros {} e {} são multiplos um do outro')
else:
    print('os numeros {} e {} não são multiplos um do outro')