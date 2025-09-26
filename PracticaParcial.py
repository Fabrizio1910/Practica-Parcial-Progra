num=int(input("Ingrese un numero: "))

if (num>0 and num%2==0 and num%5==0):
    if (num<1000):
        res=pow(num,1/3)
    elif (num>=1000 and num<=9999):
        u=num%10
        m=num//1000
        c=num//100%10
        d=num%100//10
        res=u+d+c+m
    else:
        res=pow(num,5)
    print("El resultado es: ",round(res,2))
else:
    print("El numero no cumple las condiciones")