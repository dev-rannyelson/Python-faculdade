#escreva um algoritmo em python que leia dois numeros inteiros, correspondentes ao dividendo
#e ao divisor de uma divisão, e mostra o quociente, o programa deve impedir que se efetue uma divisão
#por zero e deve imprimir uma mensagem de erro quando isso ocorrer.
dividendo = int(input('Escreva o dividendo. '))
divisor = int(input('Escreva o divisor. '))
if dividendo != 0 and divisor != 0:
    quociente = dividendo / divisor
    print(f'O numero {dividendo} dividido pelo numero {divisor} tem como quociente o numero {quociente}')
else:
    print('ERRO: NÃO PODE DIVIDIR POR ZERO')