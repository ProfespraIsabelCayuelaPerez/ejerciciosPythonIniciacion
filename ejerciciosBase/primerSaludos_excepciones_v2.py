nombre = input('¿Cúal es tu nombre: ')
print(f'Hola {nombre}')
stredad = input('¿Cuantos años tienes? ')
try: 
    edad = int(stredad)
    cadena = f'Tienes {edad} años y naciste en el año {2025 -edad}'
    print(cadena)
except:
    print('Se ha producido un error en la conversión')
print('Adios')