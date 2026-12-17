"""Return a voting status based on a calculated age.

Topic: Function arguments and documentation.
Run from the repository root with:
    python python_function/function_part_2/ex004.py
"""

def voto(anoNascimento):
    """Return a sample voting status based on the birth year.
    Arguments: anoNascimento.
    """
    from datetime import date
    ano_atual = date.today().year
    idade = ano_atual - anoNascimento

    if idade < 16:
        return f'Com {idade} anos: Não pode votar.'
    elif 16 <= idade < 18 or idade > 65:
        return f'Com {idade} anos: Voto opcional.'
    else: 
        return f'Com {idade} anos: Voto obrigatório.'

anoNascimento = int(input('Escreva o seu ano de nascimento: '))    
print(voto(anoNascimento))
