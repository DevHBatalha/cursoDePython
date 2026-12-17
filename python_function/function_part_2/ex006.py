#Ficha dos jogadores de uma equipa de futebol

def ficha(jog='<desconhecido>', gol=0):
    print(f'O jogador {jog} fez {gol} gol(s) no campeonato.')

#Programa principal
n = str(input('Nome do jogador: '))
g = str(input('Número de golos: '))
if g.isnumeric():
    g = int(g)
else:
    g = 0
if  n.strip() == '':
    ficha(gol=g)
else:
    ficha(n, g)