tradutor = {
    "maça": "apple",
    "livro": "book",
    "amor": "love",
    "casa": "house",
    "viagem": "trip"
}
palavra = input("Digite uma palavra em portugues: ")
if palavra in tradutor:
   print(f"Tradução:", tradutor[palavra])
else:
   print(f"Essa palava nao esta no dicionario.")