"""
    -> Como trabalhar com o tratamento de erros no python
"""
try:
    a = int(input('Numerador: '))
    b = int(input('Denominador: '))
    result = a / b

except (ValueError, TypeError):
    print('Tivemos um problema com os tipos de dados que você digitou.')
except ZeroDivisionError:
    print('Não é possivel dividir um número por zero!')
except KeyboardInterrupt:
    print('O utilizador preferiu não informar os dados!')
else:
    print(f'O resultado da divisão é {result:.1f}')
finally:
    print('Volte sempre! Muito obrigado!')