from math import sqrt # importando bivlioteca matematica
 
qte = 12
pun = 22.30
ptot = qte + pun
msg = "Total = "

print(msg, ptot)
print(type(ptot)) 

d = len("victor")
print(d)

e = len("victor")
print(d)

print(id(d))
print(id(e))

c = 3 ** 2
print(c)
print(type(c))

nome = "Victor"
print(f"meu nome e {nome}")

v = input()
print(v)

r = input("digite seu nome: ")
print(r)

n = '37'
print(type(n))
n = int(n)
print(type(n))


ph = float(input("Digite o valor do pH: ")) 

if ph < 7.0:
    print("Solucão ácida")
elif ph == 7.0:
    print("Solucão básica")
elif ph > 8.0:
    print("Solucão neutra")
else:
    print("alcalina")


o = int(input("Digite um numero inteiro: "))
resto = o % 2
if resto == 0:
    print(f"Numero {o} é par")
else:
    print(f"Numero {o} é impar")


h = int(input("Digite um numero inteiro: "))
v = int(input("Digite outro numero inteiro: "))
if h == v:
    print(f"Numeros {h} e {v} são iguais")
else: 
    if h < v:
        print(f"O menor número é {h}")
    else:
        print(f"O menor número é {v}")
print("Fim do programa")
