nombre = input('¿Cúal es tu nombre: ')
print('Hola ', nombre)
stredad = input('¿Cuantos años tienes? ')
try: 
    edad = int(stredad)
    print('Tienes ', edad,' años')
    nacimiento = 2025 -edad
    print('Naciste en el año ', nacimiento)
except:
    print('Se ha producido un error en la conversión')
print('Adios')