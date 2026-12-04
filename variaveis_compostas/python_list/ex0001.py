num_utilizador = []

for numeros in range(5):
    num_utilizador.append(int(input('Escreva um número inteiro: ')))

maior = max(num_utilizador)
menor = min(num_utilizador)

print(f'O maior número foi: {maior}')
print(f'O menor número foi: {menor}')


for posicao, numero in enumerate(num_utilizador):
    if numero == maior:
        print(f'O maior número está na posição {posicao + 1}.')

for posicao, numero in enumerate(num_utilizador):
    if numero == menor:
        print(f'O menor número está na posição {posicao + 1}.')