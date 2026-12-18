#Trabalhar com importações de modulos/funções
from ex001 import moeda

p = int(input('Digite o preço:€ '))

print(f'O dobro de {p} é {moeda.dobro(p)}')
print(f'A metade de {p} é {moeda.metade(p)}')
print(f'Aumentar 10% temos €{moeda.aumentar(p, 10)}')
print(f'Dimunir 10% temos €{moeda.diminuir(p, 10)}')