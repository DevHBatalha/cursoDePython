"""Validate a choice using a while loop.

Topic: While loops.
Run from the repository root with:
    python python_repeticao/repWhile/ex002.py
"""

#Programa para fazer validação de dados!
sexo = str(input('Escreva qual é o seu genero: [M/F] ')).strip().upper()[:1]
while sexo not in ('M', 'F'):
    sexo = str(input('Dados inválidos. Por favor informa o seu genero: ')).strip().upper()[:1]
print(f'Genero "{sexo}" guardado com sucesso')
