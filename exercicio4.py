lista = []

for i in range(100):
    num = int(input())
    lista.append(num)

soma = 0
for x in lista:
    soma += x

media = soma / 100

mais_proximo = lista[0]

for x in lista:
    if abs(mais_proximo - media) > abs(x - media):
        mais_proximo = x

print(mais_proximo)