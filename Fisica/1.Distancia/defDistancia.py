from math import sqrt, atan, hypot, pi, fabs

# metodo para calcular el angulo (angulo = G)
# Gx = arctan(y/x)
# Gy = arctan(x/y)
# grados = rad(180/pi)
# radianes = grados(pi/180)
# 
def grados(x):
	return x*(180/pi)

def rad(x):
	return x*(pi/180)

def angulo(x, y):

	if (x>0) and (y>0): # +x +y
		return( grados(atan(y/x)) )

	if (x<0) and (y>0): # -x +y
		return( grados(fabs(atan(x/y))) + 90 )

	if (x<0) and (y<0): # -x -y
		return( grados(atan(y/x)) + 180 )

	if (x>0) and (y<0): # +x -y
		return( grados(fabs(atan(x/y))) + 270 )
		
