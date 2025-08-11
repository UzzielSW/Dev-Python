from math import sqrt, pow, fabs, log, cos,pi

def calcular(x):
	return(log(fabs(1/cos(x))) + (1/2*(pow(cos(x),2))) + (1/4*(pow(cos(x),4))))

sup = calcular(pi/3)
inf = calcular(0)
print(sup-inf)