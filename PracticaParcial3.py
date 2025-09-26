num1=int(input("Ingrese un numero: "))
num2=int(input("Ingrese otro numero: "))
oper=input("Ingrese una operacion (+,-,*,): ")
match oper:
    case "+":
        res=num1+num2
    case "-":
        res=num1-num2
    case "*":
        res=num1*num2
    case _:
        res=0
        print("ERROR!!!")
print("El resultado es: ",res)
