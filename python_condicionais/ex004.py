"""Calculate a sample fine for speed above a threshold.

Topic: Conditionals.
Run from the repository root with:
    python python_condicionais/ex004.py
"""

velocidade_carro = int(input('Escreva a velocidade: '))

if velocidade_carro > 80: 
    multa = (velocidade_carro - 80) * 7
    print(f'A sua velocidade é {velocidade_carro}, o valor mlta é {multa}')
else:
    print(velocidade_carro)