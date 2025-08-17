a = int(input("Digite um numero inteiro: "))
b = int(input("Digite um numero inteiro: "))

try: # tenta executar o bloco de código
    r = a / b
    print(r)
except: # caso ocorra uma exceção, executa o bloco de código
    print("não foi possivel realizar a divisão")

try:
    a = int(input("Digite um numero inteiro: "))
    b = int(input("Digite um numero inteiro: "))
    r = a / b
    print(r)
except ZeroDivisionError: # exceção específica
    print("O valor de B nao pode ser zero")
except ValueError: # exceção específica
    print("Digite apenas números inteiros")
except:
    print("Erro desconhecido")
print("Fim do programa")