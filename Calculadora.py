print('Calculadora Python por @ednando.dev')

while True:
    print()
    try:
        num1 = float(input('Digite o primeiro número: '))
    except ValueError:
        print('Digite apenas números.')
        continue

    operação = input('Digite a operação (+, -, *, /) ou 0 para encerrar: ').strip()
    
    if operação == '0':
        print('Você encerrou o programa. Até mais :)')
        break
    
    if operação not in ('+', '-', '*', '/'):
        print('Opção inválida. Tente de novo.')
        continue
    
    try:
        num2 = float(input('Digite o segundo número: '))
    except ValueError:
        print('Digite apenas números.')
        continue
    
    try:
        if operação == '+':
            resultado = num1 + num2
        elif operação == '-':
            resultado = num1 - num2
        elif operação == '*':
            resultado = num1 * num2
        elif operação == '/':
            resultado = num1 / num2
    except ZeroDivisionError:
        print('Não é possível dividir por zero.')
        continue
    
    print(f'O resultado entre {num1} {operação} {num2} = {resultado}')