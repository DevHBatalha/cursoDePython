"""Demonstrate arithmetic operations on two integers.

Topic: Operators.
Run from the repository root with:
    python python_operators/operators.py
"""

num_1 = int(input('Escreva um número inteiro: '))
num_2 = int(input('Escreva um número inteiro: '))

print('-' * 28)
soma = num_1 + num_2
multi = num_1 * num_2
sub = num_1 - num_2
div = num_1 / num_2
dint = num_1 // num_2
exp = num_1 ** num_2
print('A soma é: ', soma)
print('A multiplicação é: ', multi)
print('A subtração entre é: ', sub)
print('A divisão entre é: ', div)
print('A divisão inteira é: ', dint)
print('A exponenciação é: ', exp)