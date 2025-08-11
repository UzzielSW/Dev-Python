# pag 44
# clase = modelo de objetos a crear
class Objeto(object):
    # propiedades - caracteristicas del objeto
    color = "verde"
    tamanio = "grande"
    aspecto = "feo"
    # metodos - acciones del objeto
    def flotar(self):
        print (12)

"""
A la acción de crear objetos, se la denomina “instanciar una clase” y 
dicha instancia, consiste en asignar la clase, como valor a una variable:
"""
et = Objeto()
print (et.color)
print (et.tamanio)
print (et.aspecto)
et.color = "rosa"
print (et.color)

# Herencia

class Antena(object):
    color = ""
    longitud = ""
class Pelo(object):
    color = ""
    textura = ""
class Ojo(object):
    forma = ""
    color = ""
    tamanio = ""
class Objeto2(object):
    color = ""
    tamanio = ""
    aspecto = ""
    antenas = Antena()
    ojos = Ojo()
    pelos = Pelo()
    def flotar(self):
        pass
class Dedo(object):
    longitud = ""
    forma = ""
    color = ""
class Pie(object):
    forma = ""
    color = ""
    dedos = Dedo()

# NuevoObjeto sí hereda de otra clase: Objeto2
class NuevoObjeto(Objeto2):
    pie = Pie()

    def saltar(self):
        pass

# Accediendo a los métodos y propiedades de un 
"""
Python utiliza una sintaxis muy simple: el
nombre del objeto, seguido de punto y la propiedad o método al cuál se desea acceder:

objeto = MiClase()
print (objeto.propiedad)
objeto.otra_propiedad = "Nuevo valor"
variable = objeto.metodo()
print (variable)
print (objeto.otro_metodo())
"""