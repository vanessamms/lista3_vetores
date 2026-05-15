agenda = []
telefone = 1
while True:
    telefone = int(input())
    if telefone == 0:
        break
    agenda.append(telefone)
    agenda.sort()
    print(agenda)