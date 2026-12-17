"""Access and inspect a dictionary of manager email addresses.

Topic: Dictionaries.
Run from the repository root with:
    python variaveis_compostas/python_dit/ex000.py
"""

#Primeiros passos com dicionários

emails_gerentes = {
    "Iguatemi": "iguatemi@gmail.com",
    "Plaza": "plaza@gmail.com",
    "Barra": "barra@gmail.com",
}
#Para saber o valor que está na chave "Iguatemi"
print('Para saber o valor que está na chave')
email = emails_gerentes['Iguatemi'] 
print(email)

#Para adicionar valor
emails_gerentes["Leblon"] = "leblon@gmail.com"
print(emails_gerentes)

#Para encontrar todas as chaves do dicionário
for lojas in emails_gerentes:
    print(lojas)

#Para encontrar todas as chaves do dicionário
print(emails_gerentes.keys())

#Para pegar todos os valores dentro do diconário
for lojas in emails_gerentes:
    email = emails_gerentes[lojas]
    print(email)
#Para pegar todos os valores dentro do diconário
print(emails_gerentes.values())

#para remover uma chave
emails_gerentes.pop("Leblon")
print(emails_gerentes)

#Verificar de uma chave existe ou não
if "Lebon" in emails_gerentes:
    print("Existe")
else:
    print("Não existe")



print(emails_gerentes.values())
print(emails_gerentes.keys())
print(emails_gerentes.items())