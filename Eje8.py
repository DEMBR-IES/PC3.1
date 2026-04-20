#Eje8_DEMBR

contrasenia = input("Ingrese una contrasenia: ")

longitud = len(contrasenia)

contieneN = any(char.isdigit() for char in contrasenia)

contieneM = any(char.isupper() for char in contrasenia)

if longitud >= 12 and contieneN and contieneM:
    print("Contrasenia fuerte.")
elif longitud >= 8 and (contieneN or contieneM) :
    print("Contrasenia moderada, Recomendado mejorar. ")
else:
    print ("Contrasenia debil, Cambiar inmediatamente.")

print('Longitud de la contrasenia: ', longitud)
print('¿Contiene numeros ?: ', contieneN)
print('¿Contiene mayusculas?: ', contieneM)