"""Apply a five percent discount to a product price.

Topic: Operators.
Run from the repository root with:
    python python_operators/ex004.py
"""

#Programa que calcula o desconto (5%) do produto, e mostra o novo preço após o desconto
preco = float(input('Escreva o valor do produto em euros: '))
novo = preco - (preco * 5 / 100)

print('O o produto que custava: ', preco, '€ ' ' com o desconto ', novo , '€ ')


