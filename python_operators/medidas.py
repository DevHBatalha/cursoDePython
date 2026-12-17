"""Convert metres to centimetres and millimetres.

Topic: Operators.
Run from the repository root with:
    python python_operators/medidas.py
"""

medidas_metros = float(input('Escreva um valor em metros: '))
cm = medidas_metros * 100
mm = medidas_metros * 1000
print('A médida introduzida corresponde a ', medidas_metros, 'metros ', ' equivalente a  ', cm, ' cm ',  ' e ', mm, ' mm ')