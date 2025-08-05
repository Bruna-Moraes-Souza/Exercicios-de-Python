numero=0
soma=0
for i in range(7):
    numero= int(input("digite um valor: "))
    soma+= numero
    if i == 0:
        maior = numero  
        menor = numero
    else: 
        if numero> maior:
          maior = numero 
          if numero < menor:
              menor = numero
print("o maior valor foi: ", maior)
print("o menor valor foi: ", menor)
media = soma /7
print("a media dos valores foi: ", media)