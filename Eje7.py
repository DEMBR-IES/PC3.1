#Eje7_DEMBR

Aexperiencia = int(input("Ingrese sus anios de experiencia en progrmacion: "))

tecnologia = input("¿Prefiere trabajar en (backend/fronted/fullsatck)? :").lower()

if Aexperiencia >= 5:
    senior = True
else:
    senior = False

if tecnologia == "backend" and senior:
    print('Proyecto asignado: Microservicios para banca digital')
elif tecnologia == "fronted" and senior:
    print('Proyecto asignado: Plataforma de ventas en tiempo real')
elif tecnologia == "fullstack" and senior:
    print('Proyecto asignado: Sistema ERP completo')
elif tecnologia == "backend" and not senior:
    print('Proyecto asignado: APIs basicas para e-commerce')
elif tecnologia == "frontend" and not senior:
    print('Proyecto asignado: Disenio de landing pages')
elif tecnologia == "fullstack" and not senior:
    print('Proyecto asignado: Módulo de autenticacióo de usuarios')
else:
    print('Error: Tecnologia ingresada no reconocida')