# -*- coding: utf-8 -*-
from math import sqrt, atan, hypot, pi, sin , cos
from defDistancia import *


print("""
[Coordenadas Cartesianas => Polares]

 1.Modulo 3D
 2.Modulo 2D & Vector Unitario
	
[Coordenadas Polares => Cartesianas]

 3.Conversion
""")

while 1:
	res = int(input(" opcion: "))
	print("\n")

	if res == 1:
		mod3D = "sqrt(x**2 + y**2 + z**2)"
		x = float(input(" x: "))
		y = float(input(" y: "))
		z = float(input(" z: "))

		print("\n |3D| => %.2f" % eval(mod3D))

	elif res == 2:
		mod2D = "hypot(x,y)"
		x = float(input(" x: "))
		y = float(input(" y: "))

		mod = eval(mod2D)

		print("\n |2D| => %.2f ; %.2f°" % (mod, angulo(x,y)) )
		print("\n Vector unitario: U => (%.2f , %.2f) " % ((x/mod) , (y/mod)) )

	elif res == 3:
		carty = "mod * sin(rad(ang))"
		cartx = "mod * cos(rad(ang))"
		mod = float(input(" Modulo: "))
		ang = float(input(" Angulo: "))

		print("\n V => [ %.2f <x> + %.2f <y> ]" % (eval(cartx), eval(carty)) )

	else:
		break

	input()





