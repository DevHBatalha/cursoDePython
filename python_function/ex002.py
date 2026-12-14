#Um print especial

def escreva(mensagem):
    tamanho = len(mensagem) + 4
    print('~' * tamanho)
    print(f'  {mensagem}')
    print('~' * tamanho)

#Programa principal
escreva('Hélio Batalha')
escreva('Curso de python do curso em video')