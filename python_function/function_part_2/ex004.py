

def voto(anoNascimento):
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
