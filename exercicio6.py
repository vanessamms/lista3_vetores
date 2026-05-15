n = int(input())

def ordenar(medias, nomes): #insertion sort
    n = len(medias)

    for j in range(1,n):
        i = j
        while i > 0  and medias[i] < medias[i-1]:
            medias[i], medias[i-1] = medias[i-1], medias[i]
            nomes[i], nomes[i-1] = nomes[i-1], nomes[i]
            i -= 1
    return medias, nomes

nomes = []
medias = []
for i in range(n):
    linha = input().split()
    nome = linha[0]
    matematica = int(linha[1])
    portugues = int(linha[2])
    fisica = int(linha[3])

    media = (matematica + portugues + fisica)/3

    nomes.append(nome)
    medias.append(media)

medias = [round(media, 2) for media in medias]

medias, nomes = ordenar(medias, nomes)

print(nomes)
print(medias)
