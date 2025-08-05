digite= str("digite uma letra ou um simbolo:  ")
consoante= ("B", "c", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Y", "Z")
vogal=("A", "E", "I", "O", "U")
if digite in ["A", "E", "I", "O", "U"]:
    print ("vc escreveu uma vogal!")
elif digite in ["B", "c", "D", "F", "G", "H", "J", "K", "L", "M", "N", "P", "Q", "R", "S", "T", "V", "W", "X", "Y", "Z"]:
    print ("a letra digitada e uma consoante")
else: 
    print ("a letra digitada e uma vogal")