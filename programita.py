clientes = int(input("Cantidad de clientes: "))

for c in range(clientes):
    llantas = int(input("Cantidad de llantas: "))

    if llantas < 5:
        precio = 35000
    elif llantas <= 10:
        precio = 40000
    else:
        precio = 45000

    total = llantas * precio

    print("Total a pagar: $", total)
