"""
Ejercicio Nº3
Crear un módulo que solicite al usuario el ingreso de un nombre de usuario y contraseña y
que los valide utilizando los módulos generados en los dos ejercicios anteriores.
"""
# -*- coding: utf-8 -*-
import Ejercicio1
import Ejercicio2

varName = input("ingrese su nombre: ")
varPass = input("ingrese su contraseña: ")
valN = Ejercicio1.validaciónName(varName)
valP = Ejercicio2.validaciónPassword(varPass)

print()
if valN:
    print(varName, " Nombre de usuario válido ".rjust(50-len(varName)," "))
if valP:
    print("*"*len(varPass), " contraseña de usuario válido ".rjust(50-len(varPass)," "))