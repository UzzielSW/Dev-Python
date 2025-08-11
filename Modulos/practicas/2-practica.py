from math import sqrt, pow, fabs, log

def calcular(x):
	return(((1/28)*pow(2*x-1,7/2)) + ((1/10)*pow(2*x-1,5/2)) + ((1/12)*pow(2*x-1,3/2)))

sup = calcular(7)
inf = calcular(1)

print(sup-inf)