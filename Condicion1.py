
edad = 17

#Condicion IF
if edad >=18:
    print('Es mayor de edad :)')


#Condicion IF-ELSE
if edad >=18:
    print('Es mayor de edad :)')
else:
    print('No es mayor de edad :(')


#Condicion IF-ELIF-ELSE
if edad >=18:
    print('Es mayor de edad :)')
elif edad >=65:
    print('Es adulto mayor :I')
else:
    print('No es mayor de edad :(')


#Condicion IF anidado
if edad < 18:
    print('Es menor de edad ')
    if edad >=13:
        print('Es adolecente')
    else:
        print('Es niño/a')
else:
    print('Es mayor de edad')
    