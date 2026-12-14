#Programa que calcula a áerea de um terreno retangular
print('-----------------------Calcular Área----------------------')
largura = float(input("Digite a largura do terreno em metros: "))
comprimento = float(input("Digite o comprimento do terreno em metros: "))

print('-=' * 30)
#Declaração da função
def calcularAreaTerreno(largura, comprimento):
    area = largura * comprimento
    print(f'A área de um terreno {largura} x {comprimento} é de {area}m^2')

#Chamada função e passagem dos parametros
calcularAreaTerreno(largura, comprimento)


    