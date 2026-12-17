"""Compare a name with a target using if and else.

Topic: Conditionals.
Run from the repository root with:
    python python_condicionais/ex001.py
"""

#estrutura condicional composta If, else

nome = str(input('Qual é o seu nome: '))
if nome == 'Batalha':
    print(f'Acertou no nome: {nome}')
else:
    print(f'Continua a tentar, você escreveu:  {nome}')