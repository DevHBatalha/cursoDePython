"""Return the factorial of a number.

Topic: Function arguments and documentation.
Run from the repository root with:
    python python_function/function_part_2/ex003.py
"""

#Calcular fatorial de um número apartir de uma função

def fatorial(num=1):
    """Return the factorial of a non-negative integer.
    Arguments: num.
    """
    f = 1
    for c in range(num, 0, -1):
        f *= c
    return f
n = int(input('Digite um número: '))
print(f'O fatorial de {n} é igual a {fatorial(n)}')