"""Display names and ages stored in a nested list.

Topic: Nested lists and matrices.
Run from the repository root with:
    python variaveis_compostas/python_list/lista_composta/ex00.py
"""

#Estudo de listas compostas 

pessoa = [['Hélio', 34], ['Céliny', 7], ['Herick', 12], ['Hemma', 7], ['Henrick', 2]]

for p in pessoa:
    print(f'{p[0]} tem {p[1]} anos de idade. ')
