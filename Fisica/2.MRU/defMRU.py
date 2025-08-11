# -*- coding: utf-8 -*-


def desplazamiento(opc):
	if opc == 1:
		x = "Xf - Xi"
		Xf = float(input(" Xf: "))
		Xi = float(input(" Xi: "))

		print("\n Δx => %.2f" % eval(x))
	
	if opc == 2:
		total = 0.0
		print("\n ingrese una letra para terminar")
		while 1:
			try:
				Xtotal = float(input(" Δx: "))
				total += Xtotal	
			except:
				break

		print("\n ΔxTotal => %.2f" % total)


def VelocidadMedia(opc):
	if opc == 1:
		Vprom = "x/t"
		x = float(input(" Δx: "))
		t = float(input(" Δt: "))
		return (eval(Vprom))
	
	if opc == 2:
		Vprom = "(Xf - Xi)/(Tf - Ti)"
		Xf = float(input(" Xf: "))
		Xi = float(input(" Xi: "))
		Tf = float(input(" Tf: "))
		Ti = float(input(" Ti: "))
		return (eval(Vprom))
		

def VelocidadPunto(opc):
	unidades = {"V": " m/s", "D": " m", "A": " m/s^2"}
	if opc == 1:
		ecu = input(" ecuacion: ")
		res = input(" [V, D, A]? ")
		t = float(input(" t: "))

		print(res, "=> ", eval(ecu), unidades[res])
	
	if opc == 2:
		Vx = "(X - Xo)/(T - To)"
		X  = float(input(" X: "))
		Xo = float(input(" Xo: "))
		T  = float(input(" T: "))
		To = float(input(" To: "))

		print("\n Vx => %.2f" % eval(Vx))


def AceleracionMedia(opc):
	if opc == 1:
		Aprom = "v/t"
		v = float(input(" Δv: "))
		t = float(input(" Δt: "))
		return (eval(Aprom))
	
	if opc == 2:
		Aprom = "(Vf - Vi)/(Tf - Ti)"
		Vf = float(input(" Vf: "))
		Vi = float(input(" Vi: "))
		Tf = float(input(" Tf: "))
		Ti = float(input(" Ti: "))
		return (eval(Aprom))


def AceleracionPunto():
	Vx = "(V - Vo)/(T - To)"
	V  = float(input(" V: "))
	Vo = float(input(" Vo: "))
	T  = float(input(" T: "))
	To = float(input(" To: "))
	return (eval(Vx))


def distancia(opc):
	if opc == 1:
		x = "v*t"
		v = float(input(" Δv: "))
		t = float(input(" Δt: "))
		return (eval(x))
	
	if opc == 2:
		x = "((Vi + Vf)/2)*(Tf - Ti)"
		Vi = float(input(" Vi: "))
		Vf = float(input(" Vf: "))
		Tf = float(input(" Tf: "))
		Ti = float(input(" Ti: "))
		return (eval(x))

def velocidad(opc):
	if opc == 1:
		v = "a*t"
		a = float(input(" A: "))
		t = float(input(" Δt: "))
		return (eval(v))
	
	if opc == 2:
		v = "a * (Tf - Ti)"
		a  = float(input(" A: "))
		Tf = float(input(" Tf: "))
		Ti = float(input(" Ti: "))
		return (eval(v))