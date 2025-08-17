# METODOS DE CONJUNTOS (SET)
# a ordem dos elementos nao e garantida pelo interperador
# se a ordem for importante, usar listas ou tuplas não sets

# conjunto vazio
c = set()
print(type(c))

# adiciona um elemento
c.add(1)
c.add(2)
c.add(3)
c.add(4)

#c.clear() # limpa o conjunto

d = c.copy() # copia o conjunto
id(c) # locais na memoria diferentes
id(d) # locais na memoria diferentes

c1 = {10, 20, 30, 40}
c2 = {20, 40, 250, 60}

# elementos em comum entre os conjuntos
print("###########################")
c3 = c1.intersection(c2) 
print(c3)
print("###########################\n")

print("###########################")
c1.intersection_update(c2) # remove os elementos do conjunto 1 que nao estao no conjunto 2
print(c1)
print("###########################\n")

# diferenca entre os conjuntos
print("###########################")
c1.difference(c2)
print(c1.difference(c2))
print("###########################\n")

c3 = c1.difference(c2) # diferenca entre os conjuntos
c1.difference_update(c2) # remove os elementos do conjunto 1 que estao no conjunto 2

print("###########################")
c2.discard(60) # remove o elemento do conjunto
print(c2)
print("###########################\n")

c1.isdisjoint(c2) # verifica se os conjuntos sao disjuntos (nao tem elementos em comum)
