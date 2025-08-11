from math import sqrt, pow, fabs, log

def calc(x):
	par1=sqrt((2*(x*x))+1)*(sqrt(2)*x)
	par2=log(fabs(sqrt(2*pow(x,2)+1)+(sqrt(2)*x)))
	return(par1+par2)

sup = calc(2)
inf = calc(0)

print(sup-inf)