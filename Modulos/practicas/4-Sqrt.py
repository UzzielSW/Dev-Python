from math import fabs,pow,sqrt

E = 0.000000001

def Sqrt(x):
	# paso 1
	guess = 1
	while (not(fabs(pow(guess,2) - x) < E)) :
		guess = (x/guess+guess)/2

	return guess

x = int(input("num: "))

print("raiz: ",Sqrt(x))
print(sqrt(x))
input()