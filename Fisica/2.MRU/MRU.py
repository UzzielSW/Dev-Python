# -*- coding: utf-8 -*-

from defMRU import * 


print("""
 [Movimiento Rectilineo Uniforme]
 
 1-Desplazamiento de una particula
 2-Velocidad media o promedio
 3-Velocidad instantanea & ecuacion
 4-Aceleracion media o promedio
 5-Aceleracion instantanea o punto
 6-Distancia en [V vs T]
 7-Velocidad en [A vs T]
""")

while 1:	
	opc = int(input(" opcion: "))
	print("\n")

	# desplazamiento
	if opc == 1:
		print(" 1.Δx = Xf - Xi")
		print(" 2.ΔxTotal = Δxi + ... + Δxn")
		opc = int(input(" >> "))

		desplazamiento(opc)
		
	# velocidad media
	elif opc == 2:
		print(" 1.Vprom = Δx/Δt")
		print(" 2.Vprom = (Xf - Xi)/(Tf - Ti)")
		opc = int(input(" >> "))

		if opc == 1 or opc == 2:
			print("\n Vprom = %.2f" % VelocidadMedia(opc))

	# velocidad en el punto
	elif opc == 3:
		print(" 1.Ecuacion con respecto al tiempo")
		print(" 2.Vx = (X - Xo)/(T - To)")
		opc = int(input(" >> "))

		VelocidadPunto(opc)

	# aceleracion media
	elif opc == 4:
		print(" 1.Aprom = Δv/Δt")
		print(" 2.Aprom = (Vf - Vi)/(Tf - Ti)")
		opc = int(input(" >> "))

		if opc == 1 or opc == 2:
			print("\n Aprom => %.2f" % AceleracionMedia(opc))

	# Aceleracion en el punto
	elif opc == 5:
		print(" Ax = (V - Vo)/(T - To)")
		
		print("\n Ax => %.2f" % AceleracionPunto())

	# Distancia en V vs T
	elif opc == 6:
		print(" 1.Δx = Δv * Δt")
		print(" 2.Δx = ((Vi + Vf)/2)*(Tf - Ti)")
		opc = int(input(" >> "))

		if opc == 1 or opc == 2:
			print("\n Δx => %.2f" % distancia(opc))

	# Velocidad en A vs T
	elif opc == 7:
		print(" 1.Δv = A * Δt")
		print(" 2.Δv = A * (Tf - Ti)")
		opc = int(input(" >> "))

		if opc == 1 or opc == 2:
			print("\n Δv => %.2f" % velocidad(opc))

	else:
		break

	input()