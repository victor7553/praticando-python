# elemento começa com 1
# elemento repetido não conta/ não pode ter elementos repetidos
# não mostra elementos repetidos
# não eé ordenado

c1 = {14, 42, 12, 12, 24} # Conjunto
c2 = {14, 42, 12, 12, '12'} # Conjunto com string
c3 = {14, 42, 12, 12, 12.1} # Conjunto com float se o numero tiver zero apos o ponto ele é considerado inteiro
print("conjunto c1", c1)
print("conjunto c2", c2)
print("conjunto c3", c3) 
print(type(c1)) # <class 'set'>
print(len(c1)) # 3

# passando direto no construtor
c4 = set([14, 42, 12, 12]) # pode ser passado como lista ou tupla/ aceita somente um argumento ((tupla, lista, string, etc))
print("conjunto c4", c4)

c4 = set(c1) # copiando c1 para c4
print("conjunto c4", c4)

c5 = set() # conjunto vazio'
print("conjunto c5", c5)

c4 = set(c1) # cria uma cópia de c1 que aponte aponta para outro lugar na memória
id(c1) # 140353303028224
id(c4) # 140353303028160

c4 = c1 # c4 aponta para o mesmo lugar na memória que c1
id(c1) # 140353303028224
id(c4) # 140353303028224

c1.pop()
print("conjunto c1 após pop", c1) # remove um elemento aleatório do conjunto/ erro se o conjunto estiver vazio

c2.remove(42) # remove o elemento 42 do conjunto c2
print("conjunto c2 após remove", c2) # erro se o elemento não existir/ erro se não existir o elemento

print(40 in c2)

d = c1.union(c2) # união dos conjuntos c1 e c2
print("união dos conjuntos c1 e c2", d)

c1.update(c2) # atualiza c1 com os elementos de c2
print("conjunto c1 após update com c2", c1)

c1 | c2 
print("união dos conjuntos c1 e c2 com |", c1 | c2)