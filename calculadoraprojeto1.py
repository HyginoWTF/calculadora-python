escolha = 0

while escolha != 5:
    print('=====Escolha uma forma de calculo=====')
    print('1 - Soma')
    print('2 - Subtração')
    print('3 - Divisão')
    print('4 - Multiplicação')
    print('5 - Encerrar')
    print('=======================================')
    escolha = int(input('Escolha qual conta deseja fazer: '))
   

    if escolha == 5:
        print('Encerrando a Calculadora.')

    elif escolha in (1,2,3,4):
        n1 = float(input('Escolha um número: '))
        n2 = float(input('Escolha outro número: '))
        

        if escolha == 1:
            soma = n1 + n2
            print(f'A soma entre {n1} e {n2} é: {soma}')
        elif escolha == 2:
            subtração = n1 - n2
            print(f'A subtração entre {n1} e {n2} é: {subtração}')
        elif escolha == 3:
            if n2 == 0:
                print('O número 0 não pode ser dividido')
            else:
                divisão = n1 / n2
                print(f'A divisão entre {n1} e {n2} é: {divisão}')
        elif escolha == 4:
            mult = n1 * n2
            print(f'A multiplicação entre {n1} e {n2} é: {mult}')
    else:
        print('Forma de calculo não definida.')