"""Create, update and remove dictionary entries.

Topic: Dictionaries.
Run from the repository root with:
    python variaveis_compostas/python_dit/ex00.py
"""

#Estudo de Dicionário em Python

pessoa = {'nome': 'Hélio', 'idade': 35, 'sexo': 'M'}
del pessoa ['sexo']
pessoa ["nome"] = 'Pedro'
#print(pessoa)
#print(f'O seu nome é: {pessoa["nome"]} e tens {pessoa["idade"]} o teu genéro é {pessoa["sexo"]}')
for v, k in pessoa.items():
    print(f'{v} = {k}')
