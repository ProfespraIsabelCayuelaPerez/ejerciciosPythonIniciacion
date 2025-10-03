def funcion1():
    while True:
        print('estoy dentro del while')
        error = True
        if error: 
            print('Se ha producido un error')
            return # saldrá automáticamente de la función

funcion1()