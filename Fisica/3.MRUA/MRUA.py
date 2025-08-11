# -*- coding: utf-8 -*-

from math import sqrt
from defMRUA import * 


print("""
[Mov. Rectilineo Uniforme Acelerado]

 1. Vf = Vi + a(t) 
 2. Xf = Xi + 1/2(Vi + Vf)(t)
 3. Xf = Xi + Vi(t) + 1/2(a)(t²) 
 4. Vf² = Vi² + 2(a)(Xf - Xi) 
 5. Aceleracion
 6. Tiempo
 7. Velocidad inicial
""")

while 1:	
		
	opc = int(input(" opcion: "))
	print("\n")

	# velocidad en funcion del tiempo
	if opc == 1:
		Vf = "Vi + a*t"
		Vi = float(input(" Vi: "))
		a  = float(input(" a: "))
		t  = float(input(" t: "))
		
		print("\n Vf => %.2f" % eval(Vf))
		
	# posicion en funcion del tiempo y la velocidad
	elif opc == 2:
		Xf = "Xi + 1/2*(Vi + Vf)*t "
		Xi = float(input(" Xi: "))
		Vi = float(input(" Vi: "))
		Vf = float(input(" Vf: "))
		t  = float(input(" t: "))

		print("\n Xf => %.2f" % eval(Xf))

	# posicion en funcion del tiempo
	elif opc == 3:
		Xf = "Xi + Vi*t + 1/2*a*t**2"
		Xi = float(input(" Xi: "))
		Vi = float(input(" Vi: "))
		t  = float(input(" t: "))
		a  = float(input(" a: "))

		print("\n Xf => %.2f" % eval(Xf))

	# velocidad en funcion de la posicion
	elif opc == 4:
		Vf2 = "Vi**2 + 2*a*(Xf - Xi)"
		Vi = float(input(" Vi: "))
		a  = float(input(" a: "))
		Xf = float(input(" Xf: "))
		Xi = float(input(" Xi: "))
		
		resV2 = eval(Vf2)

		print("\n Vf² => %.2f" % resV2)
		print("\n Vf => %.2f" % sqrt(resV2))

	# Aceleracion
	elif opc == 5:
		print(" 1-[ec.1] a = (Vf - Vi)/t")
		print(" 2-[ec.3] a = 2(Xf - Xi - Vi(t))/t²")
	
		opc = int(input(" >> "))
		
		if opc == 1 or opc == 2:
			print("\n a => %.2f" % Aceleracion(opc))

	
	# Tiempo
	elif opc == 6:
		print(" [ec.1] t = (Vf - Vi)/a")
		print(" [ec.2] t = 2(Xf - Xi)/(Vi + Vf)")
		print(" [ec.3] t = [t1] or [t2]\n t=(-Vi(+-)sqrt(Vi²-2(a)(Xi-Xf)))/a")
	
		opc = int(input(" >> "))

		if (opc == 1) or (opc == 2):
			print("\n t => %.2f" % Tiempo(opc))

		elif opc == 3:
			Tiempo(opc)


	# velocidad inicial
	elif opc == 7:
		print(" [ec.3] Vi = (Xf - Xi - 1/2(a)t²)/t\n")
		Vi = "(Xf - Xi - 1/2*a*t**2)/t"
		Xf = float(input(" Xf: "))
		Xi = float(input(" Xi: "))
		a  = float(input(" a: "))
		t  = float(input(" t: "))

		print("\n Vi => %.2f" % eval(Vi))

	else:
		break

	input()