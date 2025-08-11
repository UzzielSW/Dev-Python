# -*- coding: utf-8 -*-

from math import sqrt
from defMRUG import * 


print("""
 [ Movimiento en Caida Libre ]

 1. Vf = Vi - gt 
 2. Yf = Yi + 1/2(Vi + Vf)t 
 3. Yf = Yi + Vit - (1/2)gt²
 4. Vf² = Vi² - 2g(Yf - Yi)
 5. Tiempo
 6. Velocidad inicial
""")

while 1:	
	opc = int(input(" opcion: "))
	print("\n")

	# velocidad en funcion del tiempo
	if opc == 1:
		Vf = "Vi - g*t"
		Vi = float(input(" Vi: "))
		# g  = float(input(" g: "))
		t  = float(input(" t: "))

		print("\n Vf => %.2f" % eval(Vf))
		
	# posicion en funcion del tiempo y la velocidad
	elif opc == 2:
		Yf = "Yi + (1/2)*(Vi + Vf)*t"
		Yi = float(input(" Yi: "))
		Vi = float(input(" Vi: "))
		Vf = float(input(" Vf: "))
		t  = float(input(" t: "))

		print("\n Yf => %.2f" % eval(Yf))

	# posicion en funcion del tiempo
	elif opc == 3:
		Yf = "Yi + Vi*t - (1/2)*(g)*(t**2)"
		Yi = float(input(" Yi: "))
		Vi = float(input(" Vi: "))
		t  = float(input(" t: "))
		# g  = float(input(" g: "))
		
		print("\n Yf => %.2f" % eval(Yf))

	# velocidad en funcion de la posicion
	elif opc == 4:
		Vf2 = "Vi**2 - 2*(g)*(Yf - Yi)"
		Vi = float(input(" Vi: "))
		# g  = float(input(" g: "))
		Yf = float(input(" Yf: "))
		Yi = float(input(" Yi: "))
		
		resV2 = eval(Vf2)

		print("\n Vf² => %.2f" % resV2)
		print("\n Vf => %.2f" % sqrt(resV2))

	
	# Tiempo
	elif opc == 5:
		print(" [ec.1] t = (Vi - Vf)/g")
		print(" [ec.2] t = 2(Yf - Yi)/(Vi + Vf)")
		print(" [ec.3] t = [t1] or [t2]\nt=(-Vi(+-)sqrt(Vi²+2(g)(Yi-Yf)))/-g")
	
		opc = int(input(" >> "))

		if (opc == 1) or (opc == 2):
			print("\n t => %.2f" % Tiempo(opc))

		elif opc == 3:
			Tiempo(opc)


	# velocidad inicial
	elif opc == 6:
		print(" [ec.3] Vi = (Yf - Yi - 1/2(g)t²)/t\n")
		Vi = "(Yf - Yi + 1/2*g*t**2)/t"
		Yf = float(input(" Yf: "))
		Yi = float(input(" Yi: "))
		# g  = float(input(" g: "))
		t  = float(input(" t: "))

		print("\n Vi => %.2f" % eval(Vi))

	else:
		break

	input()