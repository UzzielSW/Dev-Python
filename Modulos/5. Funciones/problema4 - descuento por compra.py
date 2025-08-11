# una tienda ofrece un descuento del 15% sobre el total de la compra y un cliente desea saber finalmente cuanto debara pagar por su compra


total = float(input("Total de la compra: "))
descuento = total * 0.15

print(f"Descuento de la compra: ${descuento:.2f} ")
print(f"Total a pagar: ${(total-descuento):.2f} ")