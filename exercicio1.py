lista = []

for i in range(100):
    num = int(input())
    lista.append(num)

indices = []
chave = int(input())
for i in range(100):
    if chave == lista[i]:
        indices.append(i)

print(indices)