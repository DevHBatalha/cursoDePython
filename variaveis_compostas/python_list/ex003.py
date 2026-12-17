"""Collect unique numbers and sort them in ascending order.

Topic: Lists.
Run from the repository root with:
    python variaveis_compostas/python_list/ex003.py

Original exercise notes (Portuguese):
Crie um programa onde o usuário possa digitar vários valores numéricos e cadastre-os em uma lista. Caso o número já exista lá dentro, ele não será adicionado. No final, serão exibidos todos os valores únicos digitados, em ordem crescente.
"""
lista_num = list()

while True:
    n = int(input('Digite um número: '))
    if n not in lista_num:
        lista_num.append(n)
        print('O valor foi adicionado com sucesso!')
    else:
        print('Valor duplicado, não vou adicionar!')
    r = str(input('Quer continuar: [S/N]'))
    if r in 'Nn':
        break   
print('-=-' * 30)
lista_num.sort()
print(f'Você digitou os valores {lista_num}')
