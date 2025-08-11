# programa que calcula el area y la longitud de un circulo

from math import pi

def area(r):
    return (pi * (r**2))

def longitud(r):
    return (2 * pi * r)

print("\nArea y longitud de un circulo:")
num1 = float(input("radio(r) = "))

print(f"Area = {area(num1):.2f} ")
print(f"Longitud = {longitud(num1):.2f} ")