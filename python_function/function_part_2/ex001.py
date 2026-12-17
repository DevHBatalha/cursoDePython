"""Return a Boolean indicating whether a number is even.

Topic: Function arguments and documentation.
Run from the repository root with:
    python python_function/function_part_2/ex001.py
"""

#Função com retorno

def par(n=0):
    """Return True when the integer is even.
    Arguments: n.
    """
    if n % 2 == 0:
        return True
    else:
        return False

num = int(input('Digite um número: '))
if par(num):
    print('É par!')
else:
    print('Não é par!')