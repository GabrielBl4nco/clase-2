#forma de importar 1
#import Clases.Persona
#forma de importar 2
from Clases.Persona import *

p = Persona ("gabriel", "blanco")

#asignar valor usando el metodo Set
p.nombre = "alexander"

#llamado al metodo get usando la funcion print
print(p.nombre)

print(p.apellido)
