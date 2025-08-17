cont = 1 # Inicialização da variável de controle
while cont <= 10: # Condição de parada
    print(cont) # Corpo do laço
    cont = cont + 1 # Atualização da variável de controle
print('Fim do programa')

i = 0
while i < 5:
    i += 1 # Equivalente a i = i + 1
    if i == 4: # Se i for igual a 4, interrompe a execução do laço
        continue # Volta para o início do laço
    print(i, end='  ')

x = 1 
while True: # Laço infinito
    x = int(input('Digite um número: ')) # Solicita um número ao usuário
    if x == 0: # Se o número digitado for 0, interrompe a execução do laço
        break # Interrompe a execução do laço
    print(x) # Exibe o número digitado
print("fim do programa") # Interrompe a execução do laço

a = 1 
while a > 0: # Laço infinito
    a = int(input('Digite um número: ')) # Solicita um número ao usuário
    if a == 0: # Se o número digitado for 0, interrompe a execução do laço
        print('voce digitou zero') # Exibe a mensagem e interrompe a execução do laço
        break # Interrompe a execução do laço
    print(a) # Exibe o número digitado
else: # Executado quando a condição do laço não é satisfeita
    print(f'{a}voce digitou número negativo') # Exibe a mensagem
print("fim do programa")	