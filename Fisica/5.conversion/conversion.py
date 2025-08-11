from peso import *

def main():

	print("""

1.Libras => kilogramos
2.kilogramos => Libras	
	""")

	while 1:

		try:
			opc = int(input("opc? "))
		except ValueError:
			break

		if opc == 1:
			Lb = float(input(" Lb: "))
			print(f"\n {Lb} Lb => {Kilos(Lb):.2f} Kg")

		elif opc == 2:
			Kg = float(input(" Kg: "))
			print(f"\n {Kg} Kg => {Libras(Kg)} Lb")
		
		else:
			break

if __name__ == "__main__":
    main()