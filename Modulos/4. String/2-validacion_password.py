"""
Ejercicio Nº2
Crear un módulo para validación de contraseñas. Dicho módulo, deberá cumplir con
los siguientes criterios de aceptación:
• La contraseña debe contener un mínimo de 8 caracteres
• Una contraseña debe contener letras minúsculas, mayúsculas, números y al menos
  1 carácter no alfanumérico
• La contraseña no puede contener espacios en blanco
• Contraseña válida, retorna True
• Contraseña no válida, retorna el mensaje “La contraseña elegida no es segura”
"""
# -*- coding: utf-8 -*-

def validaciónPassword(password):
    cero = password.find("0")
    uno = password.find("1")
    dos = password.find("2")
    tres = password.find("3")
    cuatro = password.find("4")
    cinco = password.find("5")
    seis = password.find("6")
    siete = password.find("7")
    ocho = password.find("8")
    nueve = password.find("9")
    if (len(password) >= 8 and (cero!=-1 or uno!=-1 or dos!=-1 or tres!=-1 or cuatro!=-1 or cinco!=-1 or seis!=-1 or siete!=-1 or ocho!=-1 or nueve!=-1)):
        search = password.find(" ")
        if not(password.isalnum()) and not(password.isalpha()) and not(password.isdigit()) and not(password.islower()) and not(password.isupper()) and (search == -1):
            return (True)
        else:
            return (print("La contraseña elegida no es segura".center(50,"="))) 
    else:
        return (print("La contraseña elegida no es segura".center(50,"="))) 

"""
valP = validaciónPassword(input("Password: "))
if valP:
    print("Contraseña válida")
"""