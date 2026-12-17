"""Check whether an integer is even or odd.

Topic: Conditionals.
Run from the repository root with:
    python python_condicionais/ex005.py
"""

numero = int(input('Introduza um número inteiro: '))
#print('*') * 40

if numero %2 == 0:
    print(f'O número  {numero} é par ')
else:
    print(f'O número {numero} é impar')