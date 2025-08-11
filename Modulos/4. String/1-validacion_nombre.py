""" 
Ejercicio Nº1
Crear un módulo para validación de nombres de usuarios. Dicho módulo, deberá
cumplir con los siguientes criterios de aceptación:
• El nombre de usuario debe contener un mínimo de 6 caracteres y un máximo de 12
• El nombre de usuario debe ser alfanumérico
• Nombre de usuario con menos de 6 caracteres, retorna el mensaje “El nombre de
usuario debe contener al menos 6 caracteres”
• Nombre de usuario con más de 12 caracteres, retorna el mensaje “El nombre de
usuario no puede contener más de 12 caracteres”
• Nombre de usuario con caracteres distintos a los alfanuméricos, retorna el mensaje
“El nombre de usuario puede contener solo letras y números”
• Nombre de usuario válido, retorna True
"""
# -*- coding: utf-8 -*-


def validaciónName(name):
    if (len(name) >= 6) and (len(name) > 0):
        if(len(name) < 12):
            if(name.isalnum()):
                return (True)
            else:
                return (print("\nEl nombre de usuario puede contener solo letras y números"))
        else:
            return (print("\nEl nombre de usuario no puede contener más de 12 caracteres"))
    else:
        return (print("\nEl nombre de usuario debe contener al menos 6 caracteres"))

"""
valN = validaciónName(input("ingrese su nombre: "))
if(valN):
    print("Nombre de usuario válido ".center(50,"="))
"""
