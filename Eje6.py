#Eje6_DEMBR

ensendido = input("¿la computadora enciende? Y/N: ")

pititdo = input("¿Se escucha un pitido al encender? Y/N: ")

imagen = input("El monitor muestra imagen? Y/N: ")

if ensendido == "N":
    print('Diagnostico: Verificar la connexcion electrica')
else:
    if pititdo == "Y":
        print('Diagnostico: Problema de hardware')
    else:
        if imagen == "N":
            print('Diagnostico: Revisar conexion del monitor o targeta de video')
        else:
            print('Diagnnostico: La computadora enciende correctamente')