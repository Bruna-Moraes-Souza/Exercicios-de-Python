while True:
    nome= input ("digite o nome de usuario: ")
    senha= input ("digite a se senha: ")
    if nome==senha: 
        print ("erro: a senha nao pode ser igual ao nome de usuario. tente novamente. \n")
    else:
        print("usuario e senha cadastrada com sucesso!")
        break