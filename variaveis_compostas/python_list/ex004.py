"""Insert five numbers in sorted order without calling sort().

Topic: Lists.
Run from the repository root with:
    python variaveis_compostas/python_list/ex004.py

Original exercise notes (Portuguese):
Crie um programa onde o usuário possa digitar cinco valores numéricos e cadastre-os em uma lista, já na posição correta de inserção (sem usar o sort()). No final, mostre a lista ordenada na tela.
"""
numeros = []

for contador in range(5):
    numero = int(input(f'Digite o {contador + 1}º número: '))

    for posicao in range(len(numeros)):
        if numero <= numeros[posicao]:
            numeros.insert(posicao, numero)
            break
    else:
        numeros.append(numero)

print(f'Lista ordenada: {numeros}')