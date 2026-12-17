"""Calculate the mean of three grades.

Topic: Operators.
Run from the repository root with:
    python python_operators/ex003.py
"""

nota_1 = float(input('Escreva a primeira nota: '))
nota_2 = float(input('Escreva a segunda nota: '))
nota_3 = float(input('escreva a terceira nota: '))
print('*' * 40)

media = (nota_1 + nota_2 + nota_3) / 3

print('A média das notas introduzidas é: ', media, 'valores')