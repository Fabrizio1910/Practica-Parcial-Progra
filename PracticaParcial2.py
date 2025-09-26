import random
num1=random.randint(0,9)
num2=int(input("Ingrese un numero: "))
if ((num1*num2)%3==0):
    res=pow(num1,num2)
else:
    res=pow(num2,1/2)
print("El numero aleatorio es: ",num1)
print("El resultado es: ",res)