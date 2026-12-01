# %% [markdown]
# # UD 3.1 — Listas en Python
#
# Archivo preparado para trabajar con celdas # %% desde el IDE.
# Encima de cada celda aparecerá Run Cell.
#
# Dinámica: explicar los comentarios, pedir una predicción, ejecutar la celda,
# observar la salida y modificar algún valor.

# %% [markdown]
# ## 1. ¿Para qué sirven las estructuras de datos?
#
# Una variable guarda un valor. Una estructura de datos permite organizar
# varios valores relacionados.
#
# Ejemplo: guardar un alumno, un grupo completo o las tareas pendientes.

# %%
alumno = "Ana"
numero_de_tareas = 3

print("Alumno:", alumno)
print("Tareas pendientes:", numero_de_tareas)

# Para guardar muchas tareas relacionadas necesitamos una estructura.

# %% [markdown]
# ## 2. Tipos de estructuras
#
# De forma general podemos distinguir:
#
# - Estructuras estáticas: su tamaño se fija antes de ejecutar.
# - Estructuras dinámicas: pueden crecer o disminuir durante la ejecución.
# - Estructuras lineales: los elementos se organizan en secuencia.
# - Estructuras no lineales: representan relaciones como árboles o grafos.
#
# En Python, las listas son estructuras lineales y dinámicas.

# %% [markdown]
# ## 3. Crear una lista
#
# Una lista se escribe entre corchetes y sus elementos se separan por comas.
# Puede contener textos, números o incluso datos de tipos diferentes.

# %%
colores = ["rojo", "verde", "azul"]
numeros = [10, 20, 30, 40]
mezcla = [3, "Python", 7.5, True]
lista_vacia = []

print("Colores:", colores)
print("Números:", numeros)
print("Mezcla:", mezcla)
print("Lista vacía:", lista_vacia)
print("Tipo de colores:", type(colores))

# %% [markdown]
# ## 4. Crear listas con list()
#
# list() puede crear una lista a partir de una secuencia.
# Con una cadena, cada carácter se convierte en un elemento.

# %%
vocales = list("aeiou")
otra_lista = list()
lista_desde_rango = list(range(1, 4))

print("Vocales:", vocales)
print("Lista vacía:", otra_lista)
print("Lista creada desde range:", lista_desde_rango)

# %% [markdown]
# ## 5. Acceder mediante índices
#
# Como en las cadenas, el primer índice es 0.
#
# Lista: ["a", "b", "c", "d"]
# Índice:    0    1    2    3

# %%
colores = ["rojo", "verde", "azul", "amarillo"]

print("Primer color:", colores[0])
print("Tercer color:", colores[2])

# Punto de ejecución: predecir colores[1] y colores[3].
print("Segundo color:", colores[1])
print("Cuarto color:", colores[3])

# Esta línea produciría IndexError:
# print(colores[4])

# %% [markdown]
# ## 6. Índices negativos y slicing
#
# -1 es el último elemento.
# El slicing funciona igual que en las cadenas: el final no se incluye.

# %%
vocales = ["a", "e", "i", "o", "u"]

print("Última vocal:", vocales[-1])
print("Penúltima vocal:", vocales[-2])
print("vocales[1:4]:", vocales[1:4])
print("vocales[:3]:", vocales[:3])
print("vocales[2:]:", vocales[2:])
print("vocales[::2]:", vocales[::2])

# Punto de ejecución: cambiar el paso 2 por 3.

# %% [markdown]
# ## 7. Las listas son mutables
#
# A diferencia de las cadenas, una lista sí se puede modificar mediante
# un índice.

# %%
frutas = ["manzana", "pera", "plátano"]

print("Antes:", frutas)
frutas[1] = "naranja"
print("Después de modificar el índice 1:", frutas)

# %% [markdown]
# ## 8. Listas anidadas
#
# Una lista puede contener otras listas.
# Se accede utilizando dos índices: lista[fila][columna].

# %%
aulas = [
    ["Ana", "Luis"],
    ["Marta", "Juan"],
]

print("Aulas:", aulas)
print("Primer alumno de la segunda aula:", aulas[1][0])
print("Segundo alumno de la primera aula:", aulas[0][1])

# %% [markdown]
# ## 9. Añadir con append()
#
# append(elemento) añade un elemento al final.
# Modifica la lista existente.

# %%
tareas = ["programar", "probar"]
print("Antes:", tareas)

tareas.append("documentar")
print("Después de append():", tareas)

# Importante: append() añade un único elemento.

# %% [markdown]
# ## 10. Añadir con extend()
#
# extend(otra_lista) añade varios elementos individualmente.

# %%
vocales = ["a"]
vocales.extend(["e", "i", "o", "u"])
print("Después de extend():", vocales)

# Diferencia:
lista_1 = [1, 2]
lista_1.append([3, 4])
print("append([3, 4]):", lista_1)

lista_2 = [1, 2]
lista_2.extend([3, 4])
print("extend([3, 4]):", lista_2)

# %% [markdown]
# ## 11. Unir y repetir listas
#
# + crea una lista nueva uniendo dos listas.
# * repite los elementos de una lista.

# %%
lista_1 = [1, 2, 3]
lista_2 = [4, 5]

print("Unión:", lista_1 + lista_2)
print("Repetición:", ["Python"] * 3)

# %% [markdown]
# ## 12. Insertar en una posición
#
# insert(indice, elemento) introduce un elemento en una posición concreta.
# Los elementos posteriores se desplazan.

# %%
vocales = ["a", "e", "u"]
print("Antes:", vocales)

vocales.insert(2, "i")
print("Después de insert(2, 'i'):", vocales)

# %% [markdown]
# ## 13. Modificar uno o varios elementos
#
# Podemos cambiar un elemento mediante su índice.
# También podemos reemplazar un rango mediante slicing.

# %%
vocales = ["o", "o", "o", "o", "u"]

vocales[0] = "a"
print("Después de cambiar el índice 0:", vocales)

vocales[1:3] = ["e", "i"]
print("Después de cambiar un rango:", vocales)

# %% [markdown]
# ## 14. Eliminar con del
#
# del elimina un elemento usando su índice.
# También permite eliminar un rango o vaciar la lista.

# %%
vocales = ["a", "e", "i", "o", "u"]

del vocales[1]
print("Después de del vocales[1]:", vocales)

del vocales[1:3]
print("Después de borrar un rango:", vocales)

# %% [markdown]
# ## 15. Eliminar con remove(), pop() y clear()
#
# - remove(elemento) elimina la primera aparición.
# - pop(indice) devuelve y elimina un elemento.
# - pop() devuelve y elimina el último.
# - clear() vacía la lista.

# %%
letras = ["a", "b", "k", "a", "v"]
letras.remove("a")
print("Después de remove('a'):", letras)

ultimo = letras.pop()
print("Elemento extraído con pop():", ultimo)
print("Lista después de pop():", letras)

primero = letras.pop(0)
print("Elemento extraído con pop(0):", primero)
print("Lista después de pop(0):", letras)

letras.clear()
print("Después de clear():", letras)

# %% [markdown]
# ## 16. len(), for e in
#
# len() devuelve el número de elementos.
# for recorre la lista.
# in comprueba si un elemento pertenece a ella.

# %%
colores = ["azul", "blanco", "negro"]

print("Número de colores:", len(colores))

for color in colores:
    print("Color:", color)

for indice, color in enumerate(colores, start=1):
    print(f"{indice}. {color}")

print("¿Está azul?", "azul" in colores)
print("¿Está rojo?", "rojo" in colores)

# %% [markdown]
# ## 17. Contar y localizar elementos
#
# count(elemento) cuenta apariciones.
# index(elemento) devuelve la posición de la primera aparición.
# index() produce ValueError si el elemento no existe.

# %%
notas = [5, 7, 5, 8, 5, 10]

print("Veces que aparece 5:", notas.count(5))
print("Posición del primer 8:", notas.index(8))

# Esta línea produciría ValueError:
# notas.index(4)

# %% [markdown]
# ## 18. Ordenar y dar la vuelta
#
# sort() ordena la lista y modifica la lista original.
# reverse() invierte el orden de la lista.

# %%
numeros = [3, 2, 6, 1, 7, 4]
print("Antes de sort():", numeros)

numeros.sort()
print("Después de sort():", numeros)

numeros.reverse()
print("Después de reverse():", numeros)

# Punto de ejecución: cambiar los números y repetir.

# %% [markdown]
# ## 19. sort() modifica; sorted() crea otra lista
#
# Es importante distinguir ambos estilos.

# %%
original = [3, 1, 2]
ordenada = sorted(original)

print("Original:", original)
print("Nueva lista ordenada:", ordenada)

original.sort()
print("Original después de sort():", original)

# %% [markdown]
# ## 20. Cuidado: los métodos de listas suelen devolver None
#
# No debemos escribir lista = lista.sort().
# sort() modifica la lista y devuelve None.

# %%
numeros = [3, 1, 2]

resultado = numeros.sort()

print("Lista modificada:", numeros)
print("Resultado devuelto por sort():", resultado)

# Forma incorrecta, se deja comentada:
# numeros = numeros.sort()

# %% [markdown]
# ## 21. Copias y alias
#
# Si hacemos b = a, ambas variables apuntan a la misma lista.
# Para crear otra lista independiente podemos usar copy(), list() o slicing.

# %%
original = ["Python", "Kotlin"]
alias = original
copia = original.copy()

alias.append("Java")

print("Original:", original)
print("Alias:", alias)
print("Copia:", copia)

# alias y original han cambiado; copia permanece independiente.

# %%
original = [1, 2, 3]
copia_1 = list(original)
copia_2 = original[:]

copia_1.append(4)
copia_2.append(5)

print("Original:", original)
print("Copia con list():", copia_1)
print("Copia con slicing:", copia_2)

# %% [markdown]
# ## 22. Listas obtenidas con split()
#
# split() transforma una cadena en una lista de partes.
# Hay que proteger el acceso a palabras[0] si la lista está vacía.

# %%
linea = "From ana@empresa.com mensaje recibido"
palabras = linea.split()

print("Palabras:", palabras)
print("Primera palabra:", palabras[0])

# %% [markdown]
# ## 23. Depuración: evitar una lista vacía
#
# Si la cadena está vacía, split() devuelve [] y palabras[0] produce
# IndexError. Usamos un código guardián con len().

# %%
linea = ""
palabras = linea.split()

print("Resultado de split():", palabras)

if len(palabras) > 0:
    print("Primera palabra:", palabras[0])
else:
    print("No hay palabras; no se accede a palabras[0].")

# Punto de ejecución: probar una línea normal y una línea de espacios.

# %% [markdown]
# ## 24. Reto final: gestor sencillo de tareas
#
# Integramos listas, funciones, append(), remove(), in, len() y for.
# No usamos todavía listas por comprensión ni estructuras más avanzadas.

# %%
def mostrar_tareas(tareas):
    print("Tareas actuales:")
    for tarea in tareas:
        print("-", tarea)
    print("Total:", len(tareas))


def añadir_tarea(tareas, tarea):
    if tarea not in tareas:
        tareas.append(tarea)
    else:
        print("La tarea ya existe.")


def eliminar_tarea(tareas, tarea):
    if tarea in tareas:
        tareas.remove(tarea)
    else:
        print("La tarea no existe.")


tareas = ["preparar práctica", "probar código"]

mostrar_tareas(tareas)

añadir_tarea(tareas, "documentar práctica")
añadir_tarea(tareas, "probar código")
eliminar_tarea(tareas, "preparar práctica")

print()
mostrar_tareas(tareas)

# Punto de ejecución final:
# añadir una tarea, eliminar otra y ordenar la lista con sort().

# %% [markdown]
# ## 25. Operaciones agregadas
#
# Estas funciones resumen los elementos de una colección. Antes de aplicar
# min(), max() o calcular una media hay que tratar el caso de la lista vacía.

# %%
notas = [5, 7, 8, 10]
print("Suma:", sum(notas))
print("Mínima:", min(notas))
print("Máxima:", max(notas))
print("Media:", sum(notas) / len(notas))
print("¿Todas aprobadas?", all(nota >= 5 for nota in notas))
print("¿Hay alguna matrícula?", any(nota == 10 for nota in notas))

notas_vacias = []
if notas_vacias:
    print("Media vacía:", sum(notas_vacias) / len(notas_vacias))
else:
    print("No se puede calcular la media de una lista vacía.")

# %% [markdown]
# ## 26. Matrices y referencias internas
#
# Repetir una lista interna comparte la misma fila. La comprensión crea una
# fila nueva en cada iteración.

# %%
matriz_compartida = [[0] * 3] * 3
matriz_compartida[0][1] = 1
print("Filas compartidas:", matriz_compartida)

matriz = [[0] * 3 for _ in range(3)]
matriz[0][1] = 1
print("Filas independientes:", matriz)

for fila in matriz:
    for valor in fila:
        print(valor, end=" ")
    print()

# %% [markdown]
# ## 27. Ampliaciones: comprensiones y colas
#
# Las comprensiones son una forma compacta de escribir un patrón de recorrido.
# La cola se implementa con deque cuando se quitan elementos por el principio.

# %%
cuadrados_con_bucle = []
for numero in range(5):
    cuadrados_con_bucle.append(numero ** 2)

cuadrados_con_comprension = [numero ** 2 for numero in range(5)]
print("Con bucle:", cuadrados_con_bucle)
print("Con comprensión:", cuadrados_con_comprension)

from collections import deque

cola = deque(["Ana", "Luis"])
cola.append("Marta")
print("Sale de la cola:", cola.popleft())
print("Cola restante:", cola)

# %% [markdown]
# ## 28. Actividades para continuar
#
# Ampliar el gestor para que:
#
# 1. Permita marcar una tarea como terminada.
# 2. Mantenga una lista de tareas pendientes y otra de terminadas.
# 3. Permita buscar una tarea.
# 4. Muestre las tareas ordenadas.
# 5. Pruebe qué ocurre si se intenta eliminar una tarea inexistente.
# 6. Calcule el número total y la media de una lista de notas, también cuando
#    la lista está vacía.
# 7. Construya una matriz de filas independientes y explique qué ocurriría con
#    [[0] * 3] * 3.
# 8. Reescriba con una comprensión únicamente el cálculo de cuadrados y
#    compare su resultado con el del bucle.
