frase= (input("digite aqui a frase escolhida: ")).lower()
quantidade= 0 
for letra in frase: 
    if letra in "aeiou":
        quantidade= quantidade+1
print(f"voce digitou {quantidade} vogais")