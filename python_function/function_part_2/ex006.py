"""Use default arguments for a football player profile.

Topic: Function arguments and documentation.
Run from the repository root with:
    python python_function/function_part_2/ex006.py
"""

#Ficha dos jogadores de uma equipa de futebol

def ficha(jog='<desconhecido>', gol=0):
    """Display a player's name and goal count.
    Arguments: jog, gol.
    """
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