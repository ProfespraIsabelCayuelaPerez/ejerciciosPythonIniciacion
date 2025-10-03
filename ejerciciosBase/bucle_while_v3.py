# imprimos el primer múltiplo de 77
contador = 1
while contador <= 50:
    if contador % 77 == 0:
        print(contador)
        break
    contador += 1
else:
    print('No hay múltiplo')
print('Hemos terminado')