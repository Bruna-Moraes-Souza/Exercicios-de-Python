nome=str(input("Oii, qual seu nome? "))
altura=float(input("Qual a altura do seu reservatorio?  "))
largura=float(input("Qual a largura do seu reservatorio?  "))
comprimento=float(input("Qual o comprimento do seu reservatorio?  "))
consumo_diario=float(input("E qual o seu consumo diario?(em litros/dia)  "))

capacidade_cm= altura*largura*comprimento
capacidade_litros= capacidade_cm/1000

print(f"{nome}, a capacidade do seu reservatorio é de {capacidade_litros} litros: ")
autonomia= capacidade_litros/consumo_diario
print(f"{nome}, a autonimia do seu reservatorio é de {consumo_diario} dias.".format)
if autonomia <2:
    print("{}, seu consumo e elevado". format(nome))
if autonomia >2 and autonomia<=7:
    print("{}, seu consumo e moderado". format(nome))
if autonomia <7:
    print("{}, seu consumo e reduzido". format(nome))
