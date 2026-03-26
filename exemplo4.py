print('1 - soma')
print('2 - subtraçao')
print('3 mutiplicaçao')
print(' 4 divisao')
opcao = int(input('escolha um das opçoes acima: '))

numero1 = float(input('informe o primeiro numero: '))
numero2 = float(input(' informe osegundo numero: '))

if opcao == 1:
    print(f'resultado da soma: {numero1 + numero2}')
elif opcao == 2:
    print(f'print resultado da subtraçao: {numero1 - numero2}')
elif opcao == 3:
    print(f'resultado da mutiplicaçao: {numero1 * numero2}')
elif opcao == 4:
    if numero2 != 0:
        print(f'resultado da divisao: {numero1 / numero2}')
    else:
        print('nao e posssivel fazer uma divisao por zero')
else:
    print("a opçao escolhida e invalida")


