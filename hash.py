# hash calculado apartir do conteudo
# todo objeto que tem um hash pode fazer parte de um conjunto
# um consjunto que contem o mesmo conteudo tem o mesmo hash
# determina se o objeto estara no consunto ou nao
# se o conteudo mudar, o hash muda
a1 = "abcd"
a2 = "abcd" 
print(hash(a1))
print(hash(a2))

c1 = {1, 2, (1, 2, 3), "abcd"}
print(hash(1))
print(hash("abcd"))