def fatorial(n):
    if n < 0:
        return n
    else:
        fatorial = 1
        while n != 0:
            fatorial = fatorial * n
            n -= 1
        return fatorial

lista_A = list(map(int, input().split()))

n = len(lista_A)

nova  = []
for i in range(n):
    nova.append(lista_A[-i-1])
lista_A = nova

lista_B = list(map(fatorial, lista_A)) 

print(lista_B)

