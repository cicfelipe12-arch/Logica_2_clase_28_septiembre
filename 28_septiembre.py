#fundamentos arrays unidimensionales. sesion 1

#¿Que es una estrucutura de datos?
#Son formas de organizar los datos para poder usarlos de manera eficiente...(es como ordenar nuetras
# habitacones cajones de las medias contienen medias, perchas; colgar camisas, pantalaones y etc.)

#problema sin estrucutura: tengo 50 notas sueltas,,, econtrar " la de matematicas"  toma minutos.

#con estrucutura (arreglo): las guardo en un cajon con separadores numerados. Ahora se exactamente
#donde mirar.

#Arreglos, (cajon con casilleros)

# definimos un arreglo como una coleccion ordenada de elementos del mismo tipo.

#esto para lenguajes compilados, no interpretados, de tipado estricto, fuertemente tipado,
# sin inferencias de tipos

# Indices mpiezan desde cero donde el primer cajon es cero

# Tamaño, al crearlos se decide cuantos espacios van a tener.

# notas = [15, 18, 12, 20, 17]
# print(notas [1])

#como recorremos un arregle?

# para i desde 0 hasta n-1:
# mostrar notas [i]
# for i in range(len(notas)):
#     print(f"-> {notas[i]}")
    
# llenados de arreglos

#entrada simulada

# edades = [0]*5
# valores = [21, 18, 30, 25, 19]
# for i in range(5):
#     edades[i] = valores[i]
# print(edades)

# Actualizacion por indice

# nombre = ["Ana", "Luis", "Mar", "Sofi"]
# print(nombre)
# nombre[1] = "Carlos"
# print(nombre[1])
# print(nombre)

# nombre = ["Ana", "Luis", "Mar", "Sofi"]
# print(nombre)
# indice = int(input("que posicion quieres cambiar?: "))
# nombre[indice] = input("A quien vamos a integrar?: ")
# print(nombre)


# insercion conceptual: si hay espacio, " corro elementos a la derecha y pongo el primero"

# borrado conceptual: " corro elementos" a la izquierda para tapar algun hueco.

# nota... en lenguajes con listas dinamicas con python esto no es necesario.

# arr = [10, 20, 30, 40, None]
# #insertar un 25 en la posicion 2.
# for i in range (3, -1, -1): # 3, 2, 1, 0
#     arr[i+1]=arr[i]
#     print(arr)
# arr[2] = 25
# print(arr)
