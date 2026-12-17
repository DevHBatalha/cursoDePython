"""Separate input numbers into sorted even and odd lists.

Topic: Nested lists and matrices.
Run from the repository root with:
    python variaveis_compostas/python_list/lista_composta/ex002.py
"""

numero_utilizadores = [[],[]]
valor = 0
for cont in range(1 , 8):
    valor = int(input(f'Escreva o {cont}º: '))
    if valor % 2 == 0:
        numero_utilizadores[0].append(valor)
    else:
        numero_utilizadores[1].append(valor)
numero_utilizadores[0].sort()
numero_utilizadores[1].sort()
print(f'Os valores pares são {numero_utilizadores[0]}')
print(f'Os valores impares são {numero_utilizadores[1]}')