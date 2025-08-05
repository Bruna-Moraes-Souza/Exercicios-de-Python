pasta = "nomes.txt"
print("nomes do arquivo: nomes.txt \n")

# tente abrir o arquivo em modo de leitura
try:
    with open(pasta, "r") as arquivos:
        conteudo = arquivos.read()
    print(conteudo)
except FileNotFoundError:
    print(f"Erro: o arquivo '{pasta}' não foi encontrado.")