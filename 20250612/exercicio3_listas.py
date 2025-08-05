lista = []
lista2 = []
lista3 = []
while True:
    num = float(input("Digite um número (0 para parar): "))
    if num == 0:
        break
    if num != 0:
        lista.append (num)

for i in lista:
        if lista.count(i) >= 2:
            if i not in lista2:
                lista2.append(i)
        else:
            lista3.append(i)

print(f"A lista de num é:  {lista}")
print(f"A lista de num que nao se repete é:  {lista2}")
print(f"A lista de num que se repete é:  {lista3}")