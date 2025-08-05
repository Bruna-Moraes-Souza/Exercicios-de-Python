nomes = []
for i in range(3):
    nome = input(f"digite o {i+1} nome: ")
    nomes.append(nome)

nome_do_arquivo = "nomes.txt" 

#CRIANDO O ARQUIVO 
with open(nome_do_arquivo, "w") as arquivo:
    for nome in nomes:
        arquivo.write("nome\n")