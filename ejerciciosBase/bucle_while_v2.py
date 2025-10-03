# imprimimos los múltiplos de 7 hasta 100
contador = 1
while contador <= 100:
    if contador % 7 == 0:
        print(contador)
    contador += 1
print('despues de while')