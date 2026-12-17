"""Collect numbers and display them in descending order.

Topic: Lists.
Run from the repository root with:
    python variaveis_compostas/python_list/ex00.py
"""

lista_valores = list()
res = ''
while True:
    lista_valores.append(int(input('Digite um valor: ')))
    resp = input('Quer continuar [S/N]: ')
    if resp in  'Nn':
        break
print('-=-' * 10)
print(f'Você digitou {len(lista_valores)} elementos!')
lista_valores.sort(reverse=True)
print(f'Os valores em ordem decrescente são: {lista_valores}')
    
