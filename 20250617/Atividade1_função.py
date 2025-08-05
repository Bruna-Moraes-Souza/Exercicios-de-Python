# FUNÇÃO SOMA 
def soma (n1,n2): 
    soma = n1=n2
    return soma
def subtração (n1,n2):
    sub = n1-n2 
    return sub 
print('Bem vindo a calculadora')
num1 = int(input('digite o primeiro numero: '))
num2 = int(input('digite o segundo numero: '))
op = int(input('digite 1 para somar e 2 para subtrair'))

if op == 1:
    print (f' o valor de soma {num1} + {num2} = {soma(num1, num2)}')
elif op == 2:
    print(f'O valor da subtração {num1} - {num2} = {subtração(num1,num2)}')
else:
    print('Comando invalido!!')