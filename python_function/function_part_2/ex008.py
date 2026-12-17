"""Run PyHELP, an interactive interface to Python's help() function.

Topic: Function arguments and documentation.
Run from the repository root with:
    python python_function/function_part_2/ex008.py

Original exercise notes (Portuguese):
Sistema de Ajuda Python - PyHELP

Descrição:
    Este programa permite consultar a documentação de funções,
    tipos de dados e bibliotecas do Python através do terminal.

Funcionamento:
    1. Apresenta o título do sistema com cores.
    2. Solicita ao utilizador uma função ou biblioteca.
    3. Valida a entrada introduzida.
    4. Apresenta a documentação através da função help().
    5. Repete o processo até o utilizador escrever FIM.
    6. Apresenta uma mensagem de despedida.

Exemplos de pesquisa:
    print  - Ajuda sobre a função print().
    len    - Ajuda sobre a função len().
    list   - Ajuda sobre listas.
    math   - Ajuda sobre a biblioteca matemática.

Autor: Hélio Domingos Tavares Batalha
Linguagem: Python
"""


# Cores ANSI
c = (
    '\033[0m',        # 0 - sem cor
    '\033[0;30;41m',  # 1 - vermelho
    '\033[0;30;42m',  # 2 - verde
    '\033[0;30;43m',  # 3 - amarelo
    '\033[0;30;44m',  # 4 - azul
    '\033[0;30;45m',  # 5 - roxo
    '\033[0;30;47m'   # 6 - branco
)


def titulo(msg, cor=0):
    """
    Apresenta um título formatado com uma cor.

    Parâmetros:
        msg (str): Texto a apresentar.
        cor (int): Índice da cor na tupla c. Por padrão, 0.

    Exemplo:
        titulo('SISTEMA DE AJUDA', 2)
    """
    tam = len(msg) + 4
    print(c[cor] + '~' * tam)
    print(f'  {msg}  ')
    print('~' * tam + c[0])


def ajuda(com):
    """
    Consulta a documentação de uma função ou biblioteca Python.

    Parâmetros:
        com (str): Nome da função ou biblioteca.

    Exemplo:
        ajuda('math')
    """
    try:
        help(com)
    except Exception as erro:
        print(f'{c[1]}Erro ao consultar a ajuda: {erro}{c[0]}')


def menu():
    """
    Apresenta o menu principal do sistema.

    Mostra o título, exemplos de pesquisa e a opção de saída.
    """
    titulo('SISTEMA DE AJUDA PyHELP', 2)
    print('Exemplos: print, len, list, math')
    print('Escreve FIM para sair.\n')


# Programa principal
try:
    while True:
        menu()
        comando = input('Função ou biblioteca > ').strip()

        if comando.upper() == 'FIM':
            break

        if not comando:
            print(f'{c[3]}Introduz um nome válido!{c[0]}')
            continue

        titulo(f'AJUDAR COM {comando}', 6)
        ajuda(comando)

except (KeyboardInterrupt, EOFError):
    print('\nPrograma interrompido.')

finally:
    titulo('ATÉ LOGO!', 4)