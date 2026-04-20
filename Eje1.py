#Eje1_DEMBR

grados = 25

if grados > 35:
    print('ALERTA!!!!! Calor extremo')
elif grados >= 26 and grados <= 35:
    print('Hace calor')
elif grados >= 16 and grados <= 25:
    print('Clima agradable')
elif grados >= 6 and grados <= 15:
    print('Hace frio')
else:
    print('ALERTA!!!!! frio extremo')