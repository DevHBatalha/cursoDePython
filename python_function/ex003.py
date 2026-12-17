"""Count up or down with a configurable step.

Topic: Functions.
Run from the repository root with:
    python python_function/ex003.py
"""

def contador(inicio, fim, passo):
    """Print a sequence using the given start, end and step.
    Arguments: inicio, fim, passo.
    """
    if passo == 0:
        print('O passo não pode ser zero.')
        return

    passo = abs(passo)

    if inicio <= fim:
        atual = inicio
        while atual <= fim:
            print(atual, end=' ')
            atual += passo
    else:
        atual = inicio
        while atual >= fim:
            print(atual, end=' ')
            atual -= passo

    print('FIM!')


print('-=' * 25)
print('Contagem de 1 até 10:')
contador(1, 10, 1)

print('-=' * 25)
print('Contagem de 10 até 0, de 2 em 2:')
contador(10, 0, 2)

print('-=' * 25)
print('Contagem personalizada:')

inicio = int(input('Escreva um número inteiro para começar: '))
fim = int(input('Escreva o valor de paragem: '))
passo = int(input('Escreva de quanto em quanto quer a contagem: '))

contador(inicio, fim, passo)