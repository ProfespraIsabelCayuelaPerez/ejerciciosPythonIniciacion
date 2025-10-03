# deletrea palabras
cadena = input('Introduzca una palabra ')

for caracter in cadena:
    if caracter == 'l':
        continue  # repetimos desde aquí
    print(caracter)