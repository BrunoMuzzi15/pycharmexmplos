nota1 = float(input("nota1: "))
nota2 = float(input("nota2: "))
faltas = int(input("quantidade de faltas: "))

media = (nota1 + nota2) /2

if media >= 6 and faltas < 20:
    print("aluno aprovado: ")
    print(f'media: {media} ')
    print(f'faltas: {faltas}')

elif media < 6 and faltas < 20:
    print("aluno reprovado por faltas")
    print(f'media: {media} ')
    print(f'faltas: {faltas}')

else:
    print("aluno reprovado por media")
    print(f'media: {media} ')
    print(f'faltas: {faltas}')