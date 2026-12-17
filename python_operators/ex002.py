"""Calculate the double, triple and square root of a number.

Topic: Operators.
Run from the repository root with:
    python python_operators/ex002.py
"""

numero = int(input('Escreva um número: '))
print('-' * 40)
dobro = numero * 2
triplo = numero * 3
raiz_quadrada = numero ** 0.5
print('O dobro do número: ', numero , ' = ', dobro)
print('O triplo do número: ', numero, ' = ', triplo)
print('A raíz quadrada de: ', numero, ' = ' , raiz_quadrada)