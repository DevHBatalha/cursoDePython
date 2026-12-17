"""Collect three people and classify them by age.

Topic: Nested lists and matrices.
Run from the repository root with:
    python variaveis_compostas/python_list/lista_composta/ex001.py
"""

pessoas = list()
dado = list()
total_maior = total_menor = 0
for c in range(0, 3):
    dado.append(str(input('Nome: ')))
    dado.append(int(input('Idade: ')))
    pessoas.append(dado[:])
    dado.clear()
for p in pessoas:
    if p[1] >= 21:
        print(f'{p[0]} é maior de idade.')
        total_maior += 1
    else:
        print(f'{p[0]} é menor de idade.')
        total_menor += 1
print(f'Temos {total_maior} maior e {total_menor} menores de idade.')