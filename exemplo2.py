nota1 = float(input("nota1: "))
nota2 = float(input("nota2: "))
faltas = int(input("quantidade de faltas: "))

media = (nota1 + nota2) /2

if media>= 6:
    if faltas< 20:
        print("aluno aprovado")
    else:

     print(f"aluno reprovado por muitas faltas: {faltas}")
else:
    print(f"aluno reprovado por acordar 5:40 e se atrasar media baixa: {media}")

