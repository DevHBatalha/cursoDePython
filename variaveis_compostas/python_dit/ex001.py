#Programa que calcula a média da nota dos alunos
aluno = dict()
aluno['nome'] = str(input('Nome: '))
aluno['média'] = float(input(f'Média de {aluno["nome"]}: '))

if  aluno['média'] >= 7:
    aluno['situação'] = 'Aprovado'
elif 5 <= aluno ['media'] < 7:
    aluno['situação'] = 'Recuperação'
else:
    aluno['situação'] = 'Reprovado'
for k, v in aluno.items():
    print(f'{k} é igual a {v}')




