import random

clientes = []

for i in range(500):
    clientes.append(random.randint(0, 50))

print(clientes)

locacoes = []
for i in range(500):
    locacoes.append(clientes[i] // 10)

print(locacoes)