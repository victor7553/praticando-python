l = [1, 2, 3, 4, 5]
print(l)

i = 0
while i < len(l):
    print(l[i], end=' ')
    i += 1
print("\nfim do programa")

l.append(6)
l[0] = 12
del l[1]	


# fatiamento
a = [1, 23, 45, 43, 54, 53, 34]
origem = [1, 23, 45, 43, 54, 53, 34]

destino1 = origem[3:6] # destino1 = [43, 54, 53]
destino2 = origem[:4] # destino2 = [1, 23, 45, 43]
print(destino1)
print(destino2)

c = [10, 12, 14, 16, 10]
d = c[:] # d = [10, 12, 14, 16]
print(d)
print(id(c)) # id(c) = 140019000
print(id(d)) # id(d) = 140019080

print(c)

u = [1, 2, 3, 4, 5]
k = [1, 2, 3, 4, 5]

r = u + k  
print(r)