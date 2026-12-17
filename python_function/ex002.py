"""Print formatted messages with a reusable function.

Topic: Functions.
Run from the repository root with:
    python python_function/ex002.py
"""

#Um print especial

def escreva(mensagem):
    """Print a message framed by lines of matching length.
    Arguments: mensagem.
    """
    tamanho = len(mensagem) + 4
    print('~' * tamanho)
    print(f'  {mensagem}')
    print('~' * tamanho)

#Programa principal
escreva('Hélio Batalha')
escreva('Curso de python do curso em video')