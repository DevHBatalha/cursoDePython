"""Summarize multiple grades using variadic arguments and a dictionary.

Topic: Function arguments and documentation.
Run from the repository root with:
    python python_function/function_part_2/ex007.py
"""

def notas(*n, sit=False):
    """
        -> Função para analisar notas e situações de vários alunos.
        :param n: uma ou mais notas dos alunos (aceita várias)
        :param sit: valor opcional, indica se deve ou não adicionar a situação
        :retturn: dicionário com várias informações sobre a situação da turma.
    """
    r = dict()
    r['total'] = len(n)
    r['naior'] = max(n)
    r['menor'] = min(n)
    r['média'] = sum(n)/len(n)
    if sit:
        if r['média'] >= 7:
            r['situação'] = 'BOA'
        elif r['média'] >= 5:
            r['situação'] = 'RAZOÁVEL'
        else:
            r['situação'] = 'RUIM'

    return r

#Programa principal
help(notas)
resp = notas(5.5, 2.5, 8.5, sit=True)
print(resp)
