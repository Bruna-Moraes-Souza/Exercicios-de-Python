nome_do_arquivo = "20250729\\exemplo4.txt"

#ESCREVENDO O ARQUIVO
with open(nome_do_arquivo, "a") as arquivo:
    arquivo.write("Primeira\n")
    arquivo.write("Segundo\n")
    arquivo.write("Terceiro\n")

#ABRINDO ARQUIVO
with open(nome_do_arquivo, "r") as arquivo:
    # LINHA TODA 
    linha = arquivo.readline()
    print(f"1: {linha}")
    # SOMENTE 5 CARACTERISTICA
    linha = arquivo.readline(5)
    print(f"2: {linha}")
    # SOMENTE 10 CARACTERISTICA OU FIM DA LINHA
    linha = arquivo.readline(10)
    print(f"3: {linha}")
    # SOMENTE 10 CARACTERISTICA OU FIM DA LINHA
    linha = arquivo.readline(10)
    print(f"4: {linha}")