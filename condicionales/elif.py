ingreso_mensual = 72000
gasto_mensual = 8000

#if anidados y else if (elif)
if ingreso_mensual > 10000:
    if ingreso_mensual - gasto_mensual > 3000:
        print("ahora si estas bien")
    else:
        print("y pa, estas gastando una banda, hay que ver si te alcanza")
    
elif ingreso_mensual > 1000:
    print ("estas bien en latinoamerica")
    
elif ingreso_mensual > 500:
    print("estas bien en colombia")

elif ingreso_mensual > 200:
    print("esta bien en venezuela")
    
    
else:
    print("sos pobre")
    
