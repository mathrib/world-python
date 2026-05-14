import hashlib

#1-verificando os algoritimos
print(hashlib.algorithms_available)
print(" ")
#2-algoritimos disponivies de acordo com o so
print(hashlib.algorithms_guaranteed)
print(" ")
#3-utilizando o sha256
algorithm = hashlib.sha256()
print(algorithm.digest())
message = "A melhor forma de prever o futuro é criá-lo".encode()
algorithm.update(message)
print(algorithm.hexdigest())

#4-MD5
md5 = hashlib.md5()
md5.update(message)
print(md5.hexdigest())