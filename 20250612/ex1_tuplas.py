import random
nomes = []
sorteados = []
while True: 
    nome = input("Digite um nome (ou enter para parar): ")
    if nome == "":
        break
    nomes.append(nome)
    while nomes:
        indice = random.randint(0, len(nomes) -1)
        nome_sorteado = nomes [indice]
        sorteados.append(nome_sorteado)
        nomes.pop(indice)
print(" Nomes sorteados na ordem: ")
for i in range(len(sorteados)):
    print(f"{i+1}º: {sorteados[i]}")