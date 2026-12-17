"""Calculate the predecessor and successor of an integer.

Topic: Operators.
Run from the repository root with:
    python python_operators/ex001.py
"""

# criar um programa que mostra o seu antesucessor, prosucessor!
numero = int(input('Escreva um número inteiro: '))
predecessor = numero - 1
sucessor = numero + 1
print('O número digitado foi ', numero , ' o seu predesucessor é ', predecessor, 'e o seu sucessor é: ', sucessor)
