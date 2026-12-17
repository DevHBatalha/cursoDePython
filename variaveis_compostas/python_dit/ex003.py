"""Collect employment details and estimate retirement age using a sample rule.

Topic: Dictionaries.
Run from the repository root with:
    python variaveis_compostas/python_dit/ex003.py

Original exercise notes (Portuguese):
Lê o nome, o ano de nascimento e a carteira de trabalho.
Se a pessoa tiver CTPS, lê também o ano de contratação e o salário
e calcula a idade estimada de aposentadoria.
"""

from datetime import datetime

dados = {}

dados['nome'] = input('Nome: ')
ano_nascimento = int(input('Ano de nascimento: '))

ano_atual = datetime.now().year
dados['idade'] = ano_atual - ano_nascimento
dados['ctps'] = int(input('Carteira de Trabalho (0 se não tem): '))

if dados['ctps'] != 0:
    dados['contratacao'] = int(input('Ano de contratação: '))
    dados['salario'] = float(input('Salário: € '))

    anos_trabalhados = ano_atual - dados['contratacao']
    anos_que_faltam = max(0, 35 - anos_trabalhados)

    dados['aposentadoria'] = dados['idade'] + anos_que_faltam

print('-' * 40)

for chave, valor in dados.items():
    print(f'{chave.capitalize()}: {valor}')