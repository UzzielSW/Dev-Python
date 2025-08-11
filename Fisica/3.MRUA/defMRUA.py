from math import sqrt

def Aceleracion(opc):
	if opc == 1:
		a = "(Vf - Vi)/t"
		Vf = float(input(" Vf: "))
		Vi = float(input(" Vi: "))
		t  = float(input(" t: "))
		return(eval(a))

	elif opc == 2:
		a = "2*(Xf - Xi - Vi*t)/t**2"
		Xf = float(input(" Xf: "))
		Xi = float(input(" Xi: "))
		Vi = float(input(" Vi: "))
		t  = float(input(" t: "))
		return(eval(a))


# tiempo
def Tiempo(opc):
	if opc == 1:
		t = "(Vf - Vi)/a"
		Vf = float(input(" Vf: "))
		Vi = float(input(" Vi: "))
		a  = float(input(" a: "))
		return(eval(t))

	if opc == 2:
		t = "2*((Xf - Xi)/(Vi + Vf))"
		Xf = float(input(" Xf: "))
		Xi = float(input(" Xi: "))
		Vi = float(input(" Vi: "))
		Vf = float(input(" Vf: "))
		return(eval(t))

	elif opc == 3:
		t1 = "(-Vi + sqrt(Vi**2 - 2*a*(Xi - Xf)))/a"
		t2 = "(-Vi - sqrt(Vi**2 - 2*a*(Xi - Xf)))/a"
		Vi = float(input(" Vi: "))
		a  = float(input(" a: "))
		Xi = float(input(" Xi: "))
		Xf = float(input(" Xf: "))

		print("\n t1 => %.2f" % eval(t1))
		print("\n t2 => %.2f" % eval(t2))
