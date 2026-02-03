diccionario = {
   0 : "carlos mario",
   1 : "perez",
   2 : 10000
}

claves = diccionario[2]




diccionario = {
    'nombre' : "carlos mario",
    'apellido' : "perez",
    'subs' : 10000
}

#nos devuelve un objeto dict_item
claves = diccionario.keys()

#obteniendo un lelemento  con get() (si no encuentra nada el programa continua)
valor_de_kasdks = diccionario.get('kasdks')
print("hola papá, el programa continua")

claves = diccionario.get('subs')


#eliminanndo todo del diccionario
#diccionario.clear()

#eliminando un elemento del diccionario (con pop)
#diccionario.pop('apellido')


#obteniendo un elemento dict_items iterable
diccionario_iterable = diccionario.items()



print(diccionario_iterable)
print(claves)

