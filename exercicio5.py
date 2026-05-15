v1 = list(map(int, input().split()))
v2 = list(map(int, input().split()))

if len(v1) < len(v2):
    menor = v1
    maior = v2
else:
    menor = v2
    maior = v1

v3 = []
for i in range(len(menor)):
    v3.append(menor[i])
    v3.append(maior[i])

v3 += maior[-(len(maior)-len(menor)):]

print(v3)
