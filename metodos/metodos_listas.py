lista = list([34,56,23,True])

#devuelve cantidad de elementos de la lista 
cantidad_elementos = len(lista)

#agregando un elemento a la lista
#agregando_con_append = lista.append("JAJAJAJA")

lista.append(65)


#agregando un elemento a la lista en un indice específico
lista.insert(2,"TOMA MAMA")


#agregando varios elementos a la lista
lista.extend([2030])


#eliminando un elemento de la lista (por su indice)
print(len(lista))
lista.pop(-1) #-1 para eliminar el último elemento, -2 para elliminar anteultimo, y asi sucesivamente


#removiendo un elemento de la lista poor su valor
lista.remove("dalto")


#eliminando todos los elementos de la lista
#lista.clear()


#ordenando la lista (si usamos el parametro  reverse=True lo ordena en orden inverso)
lista.sort(reverse=True)



print(lista)
