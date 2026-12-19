def leiaInt(msg):
    while True:
        try:
            n = int(input(msg))
        except (ValueError, TypeError):
            print('ERRO: por favor, digite um número inteiro válido.')
            continue
        except (KeyboardInterrupt):
            print('Utilizador preferiu não digitar este número.')
            return 0
        else:
            return n

numInteiro = leiaInt(input('Digite um número inteiro: '))
print(f'O valor digitado foi {numInteiro}')


