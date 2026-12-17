"""Calculate the mean of values in a list.

Topic: Nested lists and matrices.
Run from the repository root with:
    python variaveis_compostas/python_list/lista_composta/media.py
"""

valores = [12, 18, 25, 30, 41]
soma = 0
for v in valores:
    soma += v
media = soma / len(valores)
print(media)