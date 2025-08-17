# case seria um if sem else
# a ordem da chamada não atrapalha a execução (_) sempre chamado por ultimo
n = -1
while n != 0:
    n = int(input("Digite um inteiro: "))
    match n:
        case 1: # caso numero digitado for 1
            print('voce digitou um')
        case 2: # caso numero digitado for 2
            print('voce digitou dois')
        case 3: # caso numero digitado for 3
            print('voce digitou tres')
        case _: #para qualquer resuktado fora do esperado, sempre o ultimo a ser chamado
            print('voce digitou outra coisa')
print('fim do programa')