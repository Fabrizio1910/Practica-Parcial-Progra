qPro=int(input("Ingrese la cantidad de producto: "))
repuesto=int(input("Ingrese la cantidad de repuestos: "))
marca=input("Ingrese la marca (A,B,C): ")
match repuesto:
    case 1010:
        p1=50
        p2=65
        p3=90
    case 1050:
        p1=60.5
        p2=75.5
        p3=95.5
match marca:
    case "A":
        precio=p1
    case "B":
        precio=p2
    case "C":
        precio=p3
iC=qPro*precio
if (iC<=100):
    iD=iC*0.10
elif (iC<=500):
    iD=iC*0.15
else:
    iD=iC*0.18
iP=iC-iD
print("Mostrar el importe a pagar: ",round(iP,2))
print("Mostrar el importe del descuento: ",iD)
print("Mostrar el importe de la compra: ",iC)