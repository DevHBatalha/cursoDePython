"""Calculate a square root with math.sqrt().

Topic: Standard library modules.
Run from the repository root with:
    python modulos/ex001.py
"""

from math import sqrt

numero = float(input('Escreva um número para ver a sua raíz: '))
raiz = sqrt(numero)
print (f'A raíz quadrada do: {numero} =  {raiz}')