"""Repeat number input until the user chooses to stop.

Topic: While loops.
Run from the repository root with:
    python python_repeticao/repWhile/ex001.py
"""

r = 'S'
while r == 'S':
    n = int(input('Escreva um número inteiro: '))
    r = str(input('Quer continuar [S/N] ')).strip().upper()
print('')