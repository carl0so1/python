
#creando una lista (pueden modificar)
lista = ["carlos mario","soy mario",True,1.78]

#creando una tupla (no pueden modificar)
tupla = ("carlos mario","soy mario",True,1.78)

#esto es válido
lista[3] = "Maquinola"
#esta no
#tupla[3] = "Maquinola"  


#creando un conjunto (set) (no se accede a elementos por indice, no alamcenan datos duplicados)

conjunto = {"carlos mario","soy mario",True,1.78,"carlos mario"}


#creando un diccionario (dict)
diccionario = {
    'nombre' : "carlos mario",
    'canal' : "soy mario",
    'le_gusta_el_videojuego' : True,
    'altura' : 1.78,
    'dato_duplicado' : "soy mario"
}


print(diccionario['altura']  + 2)
print(lista[3])

