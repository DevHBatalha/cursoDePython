"""Convert Celsius to Fahrenheit.

Topic: Operators.
Run from the repository root with:
    python python_operators/ex006.py
"""

# Um programa que faça a conversão da temperatuda de Celsius para faraneit!

temperatura_celsius = float(input('Introduza o valor da temperatura em grau celsius: '))

fahrenheit = (temperatura_celsius * 9)/5 + 32

print(f'A temperatura em Fahrenheit é: {fahrenheit}')