"""Count through a user-defined range with a chosen step.

Topic: For loops.
Run from the repository root with:
    python python_repeticao/repFor/ex002.py
"""

inicio = int(input('Escreva de onde quer começar: '))
paragem = int(input('Escreva a onde quer parar: '))
passo = int(input('Escreva o passo: '))

for c in range(inicio, paragem + 1, passo):
    print(c)