#Eje10_DEMBR

nombre = input("Ingrese su nombre: ")

proyectos = int(input("¿Cuantos proyectos completo este anio?: "))

cursos = int(input("¿Cuantos cursos de formacion completo este anio?: "))

reconocimiento = input("¿Recibio algun reconocimiento oficial?  Y/N: ").lower()

if proyectos >= 5 and cursos >= 3 and reconocimiento == "si":
    print (nombre, ', ¡Felicidades! Eres elegible para el bono maximo')
elif proyectos >= 3 and cursos >= 2:
    print (nombre, ', Eres elegible para un bono estandar')
elif proyectos >= 1:
    print (nombre, ', Recibiras un bono de participación')
else:
    print (nombre, ', No calificas para bono este año, ¡Animo para la próxima!')