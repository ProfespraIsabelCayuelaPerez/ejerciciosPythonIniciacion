year = int(input('Introduce el año: '))
if (year % 4) == 0 and ((year % 400) == 0 or not((year % 100) == 0)):
    print('Es bisiesto!!')
else:
    print('No es bisiesto!!')
    