"""Inspect a counting function's docstring with help().

Topic: Function arguments and documentation.
Run from the repository root with:
    python python_function/function_part_2/ex00.py
"""

#DocString 

def contador(i, f, p):
    """
    -> Faz uma contagem e mostra na tela.
    :param i: início da contagem
    :param f: fim da contagem
    :param p: passo da contagem
    :return: sem retorno
    :Função criado por Hélio Batalha
    """
    c = i
    while c <= f:
        print(f'{c} ', end='')
        c += p
    print('FIM!')
    
help(contador)