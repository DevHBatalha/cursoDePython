def notas(*n, sit=False):
    r = dict()
    r['total'] = len(n)
    r['naior'] = max(n)
    r['menor'] = min(n)
    r['média'] = sum(n)/len(n)
    if sit:
        if r['média'] >= 7:
            r['situação'] = 'BOA'
        elif r['média'] >= 5:
            r['situação'] = 'RAZOÁVEL'
        else:
            r['situação'] = 'RUIM'

    return r

#Programa principal
resp = notas(5.5, 2.5, 8.5, sit=True)
print(resp)