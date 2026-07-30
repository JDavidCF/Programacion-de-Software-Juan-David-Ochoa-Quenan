compra = float("Ingrese el valor de la compra:")

if compra<100.000:
    descuento=0.10
elif compra<200.000:
    descuento=0.20
elif compra<300.000:
    descuento=0.30
else:    

    descuento=0.60

total= compra -(compra*descuento)

print ("EL descuento es de:", descuento*100,"%")
print("El valor para pagar es de:",total)