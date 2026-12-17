"""Populate and display a three-by-three matrix.

Topic: Nested lists and matrices.
Run from the repository root with:
    python variaveis_compostas/python_list/lista_composta/ex003.py
"""

#Estudo de Matriz em Python
matriz = [[0,0,0], [0,0,0],[0,0,0]]
for l in range(0 , 3):
    for c in range(0, 3):
        matriz[l][c] = int(input(f'Digite um valor para [{l}, {c}]: '))
print('-=-' * 30)
for l in range(0 , 3):
    for c in range(0 ,3):
        print(f'[{matriz[l][c]:^5}]', end='')
    print()