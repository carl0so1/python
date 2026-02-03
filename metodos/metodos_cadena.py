cadena1 = "123456789"
cadena2 = "Bienvenido Mario"

resultado = dir(cadena1)


#convierte a mayusculas
resultado = cadena1.upper()
#convierte a minusculas
resultado = cadena1.lower()

#primera letra en mayuscula
primer_letra_mayusc = cadena1.capitalize()

#buscamos una cadena en otra cadena, si no hay coincidencias devuelve -1
busqueda_find = cadena1.find("c")


#buscamos una cadena en otra cadena, si no hay coincidencias lanza una excepcion
busqueda_index = cadena1.index("a")


#si es numerico devuelve True, si no False
es_numerico = cadena1.isnumeric()

#si es alfanumerico devuelve True, si no False
es_alfanumerico = cadena1.isalpha()



print(es_alfanumerico)