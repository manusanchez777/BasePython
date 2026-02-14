milista = [1, "hola", True,20.4] # Crea una lista con diferentes tipos de datos
print(milista) # Imprime la lista completa
milista.append("Adiós") # Agrega un elemento al final de la lista
print(milista) # Imprime la lista después de agregar un nuevo elemento
milista.insert(1,300) # Inserta un elemento en la posición 2
print(milista) # Imprime la lista después de la inserción



for clave in milista: # Itera sobre cada elemento de la lista
    print(f"campo: {clave}") # Imprime cada elemento de la lista con un formato específico

print ("esta por fuera del for porque no esta en el mismo nivel del print de la linea de código anterior") # Imprime un mensaje después del ciclo for, indicando que está fuera del bucle
