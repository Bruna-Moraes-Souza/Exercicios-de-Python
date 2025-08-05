resposta_correta = "VATICANO"
resposta= "VATICANO"
while resposta != resposta_correta:
   resposta= str (input("qual é o menor país do mundo?"))
   resposta_ma = resposta.upper()
   if resposta == resposta_correta:
      print("sua resposta ta correta!")
      break
   else:
   print("resposta incorreta!")