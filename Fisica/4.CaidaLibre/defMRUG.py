from math import sqrt
g = 9.8

# tiempo
def Tiempo(opc):
	if opc == 1:
		t = "(Vi - Vf)/g"
		Vf = float(input(" Vf: "))
		Vi = float(input(" Vi: "))
		# g  = float(input(" g: "))
		return(eval(t))

	if opc == 2:
		t = "2*((Yf - Yi)/(Vi + Vf))"
		Yf = float(input(" Yf: "))
		Yi = float(input(" Yi: "))
		Vi = float(input(" Vi: "))
		Vf = float(input(" Vf: "))
		return(eval(t))

	elif opc == 3:
		t1 = "(-Vi - sqrt(Vi**2 + 2*g*(Yi - Yf))) / -g"
		t2 = "(-Vi + sqrt(Vi**2 + 2*g*(Yi - Yf))) / -g"
		Vi = float(input(" Vi: "))
		# g  = float(input(" g: "))
		Yi = float(input(" Yi: "))
		Yf = float(input(" Yf: "))

		print("\n t1 => %.2f" % eval(t1))
		print("\n t2 => %.2f" % eval(t2))
