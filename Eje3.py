#Eje3_DEMBR

monto = 150

if monto > 500:
    print('Por su monto obtiene un descunto del 20%')
elif monto >= 300 and monto <= 500:
    print('Por su monto obtiene un descunto del 15%')
elif monto >= 100 and monto <= 299:
    print('Por su monto obtiene un descunto del 10%')
else:
    print('Lo sentimos, su monto no aplica para un descuento')