print ('Calculadora Python por @ednando.dev')
num1 = float(input('Digite o primeiro número: '))
operação = input('Escolha uma operação: \n 1 - Adição\n 2 - Subtração\n 3 - Multiplicação\n 4 - Divisão\n 0 - Encerrar\n')
num2 = float(input('Digite o segundo número: '))
if operação == '1':
    resultado = num1 + num2
    print ((f'O resultado da soma entre {num1} e {num2} é: {resultado}'))
elif operação == '2':
    resultado = num1 - num2
    print((f'O resultado da subtração entre {num1} e {num2} é: {resultado}'))
elif operação == '3':
     resultado = num1 * num2
     print((f'O resultado da multiplicação entre {num1} e {num2} é: {resultado}'))
elif operação == '4':
    if num2 != 0:
     resultado = num1 / num2
     print((f'O resultado da divisão entre {num1} e {num2} é: {resultado}'))
elif operação == '0':
     print('Encerrou o programa')
else: print('Erro')