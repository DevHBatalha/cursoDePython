def aumentar(preco = 0, taxa = 0, formato=False):
    """
    -> Calcula o aumento de um determinado preço,
        retornando o resultado com ou sem formatação.
        :param preco: o preço que se quer reajustar
        :param taxa: qual é a porcentagem do aumento.
        :param formato: quer a saída formatada ou não?
        :return: o valor reajustado, com ou sem formato.
    
    """
    res = preco + (preco * taxa / 100)
    return res if formato is False else moeda(res)


def diminuir(preco = 0, taxa = 0, formato=False):
    res =  preco - (preco * taxa / 100)
    return res if formato is False else moeda(res)


def dobro(preco = 0, formato=False):
    res = preco * 2
    return res if not formato  else moeda(res)


def metade(preco = 0, formato=False):
    res = preco/2
    return res if not formato  else moeda(res)

def moeda(preco = 0, moeda = '€'):
    return f'{moeda}{preco:.2f}'.replace('.', ',')
def resumo(preco=0, taxaa=10, taxar=5):
    print('-' * 30)
    print('RESUMO DO VALOR'.center(30))
    print('-' * 30)
    print(f'Preço original: {moeda(preco)}')
    print(f'Aumento de {taxaa}%: {aumentar(preco, taxaa, True)}')
    print(f'Redução de {taxar}%: {diminuir(preco, taxar, True)}')
    print(f'Dobro: {dobro(preco, True)}')
    print(f'Metade: {metade(preco, True)}')
