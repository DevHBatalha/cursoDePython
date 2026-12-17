"""Collect five integers and find their minimum and maximum.

Topic: Lists.
Run from the repository root with:
    python variaveis_compostas/python_list/ex002.py
"""

#Programa que recebe 5 números e mostra qual é o maior

lista_num = []
for c in range(0, 5):
    lista_num.append(int(input(f'Escreva o valor na posição {c}:')))
print('-=-' * 10)
print(lista_num)
maior = max(lista_num)
menor = min(lista_num)

print(f'O mair número digitado foi {maior}')
print(f'O mair número digitado foi {menor}')