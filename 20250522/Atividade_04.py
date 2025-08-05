nome=str(input("Qual seu nome?  "))
idade= int(input("Qual sua idade?  "))
CNH = False
possui_veiculo=False
if idade>=18:
    if CNH:
        print("Pode dirigir")
    else:
        print("Precisa tirar a carteira")
else:
    print("Muito jovem para dirigir")
    if possui_veiculo:
        print("Precisa comprar um veiculo!")