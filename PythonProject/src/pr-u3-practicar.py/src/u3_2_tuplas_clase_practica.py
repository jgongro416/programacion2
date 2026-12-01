# %% [markdown]
# # UD 3.2 — Tuplas en Python
#
# Archivo preparado para trabajar con celdas # %% desde el IDE.
# Encima de cada celda aparecerá Run Cell.
#
# Dinámica: explicar los comentarios, pedir una predicción, ejecutar la celda,
# observar la salida y modificar algún valor.

# %% [markdown]
# ## 1. Una tupla representa un dato estable
#
# Una tupla agrupa varios valores y conserva su orden. Es útil cuando el
# conjunto de datos forma una unidad que no debería modificarse por accidente.

# %%
punto = (10, 20)
fecha = (2026, 11, 18)
color_rgb = (34, 139, 230)

print("Punto:", punto)
print("Fecha:", fecha)
print("Color RGB:", color_rgb)
print("Tipo de punto:", type(punto))

# Antes de ejecutar: ¿qué elemento ocupa la posición 0 de fecha?

# %% [markdown]
# ## 2. Crear tuplas
#
# Los elementos se separan por comas. Los paréntesis hacen más visible la
# intención, pero la coma es la que crea la tupla.

# %%
vacia_1 = ()
vacia_2 = tuple()
vocales = ("a", "e", "i", "o", "u")
datos_mixtos = (3, "Python", 7.5, True)
coordenadas = 41.3874, 2.1686

print("Vacía:", vacia_1)
print("Otra vacía:", vacia_2)
print("Vocales:", vocales)
print("Datos mixtos:", datos_mixtos)
print("Coordenadas:", coordenadas)

# %% [markdown]
# ## 3. La tupla unitaria necesita una coma
#
# `(5)` es un entero entre paréntesis; `(5,)` sí es una tupla de un elemento.

# %%
una_tupla = (5,)
no_es_tupla = (5)

print("(5,):", una_tupla, type(una_tupla))
print("(5):", no_es_tupla, type(no_es_tupla))

# Punto de ejecución: prueba también `("Python",)` y `("Python")`.

# %% [markdown]
# ## 4. Empaquetar y desempaquetar
#
# Python puede empaquetar valores separados por comas en una tupla y después
# asignar cada elemento a una variable.

# %%
punto = 10, 20
x, y = punto

print("Tupla empaquetada:", punto)
print("x:", x)
print("y:", y)

# Punto de ejecución: cambia el número de variables y observa el ValueError.
# a, b = (1, 2, 3)

# %% [markdown]
# ## 5. Elegir entre lista y tupla
#
# Una lista es adecuada para una colección que crece o cambia. Una tupla
# expresa un registro ordenado y estable.

# %%
tareas = ["leer", "practicar"]
tareas.append("repasar")

fecha = (2026, 11, 18)
# fecha.append(19)  # Error: las tuplas no tienen append().

print("Lista de tareas:", tareas)
print("Fecha estable:", fecha)

# Pregunta: ¿usarías lista o tupla para un punto (x, y)? ¿Y para tareas?

# %% [markdown]
# ## 6. Construir tuplas con tuple()
#
# tuple(iterable) recorre otro objeto y crea una tupla con sus elementos.

# %%
desde_lista = tuple([1, 2, 3])
desde_cadena = tuple("sol")
desde_rango = tuple(range(3))

print("Desde lista:", desde_lista)
print("Desde cadena:", desde_cadena)
print("Desde range:", desde_rango)

coordenadas = (10, 20)
coordenadas_editables = list(coordenadas)
coordenadas_editables.append(30)
coordenadas_nuevas = tuple(coordenadas_editables)
print("Tupla original:", coordenadas)
print("Tupla nueva:", coordenadas_nuevas)

# %% [markdown]
# ## 7. Índices positivos
#
# Como en las cadenas y las listas, el primer índice es 0.

# %%
vocales = ("a", "e", "i", "o", "u")

print("Primera vocal:", vocales[0])
print("Tercera vocal:", vocales[2])
print("Última vocal:", vocales[4])

# Esta línea produciría IndexError:
# print(vocales[5])

# Punto de ejecución: predice vocales[1] y vocales[3].

# %% [markdown]
# ## 8. Índices negativos y slicing
#
# El índice -1 representa el último elemento. Las rebanadas incluyen el inicio
# y excluyen el final, y devuelven otra tupla.

# %%
letras = ("a", "b", "c", "d", "e", "f")

print("Última:", letras[-1])
print("Penúltima:", letras[-2])
print("letras[1:4]:", letras[1:4])
print("letras[:3]:", letras[:3])
print("letras[3:]:", letras[3:])
print("letras[::2]:", letras[::2])
print("letras[::-1]:", letras[::-1])

# Punto de ejecución: cambia el paso 2 por 3.

# %% [markdown]
# ## 9. Longitud, pertenencia y recorridos
#
# len() cuenta elementos, in comprueba pertenencia y for recorre la tupla.

# %%
colores = ("azul", "blanco", "negro")

print("Longitud:", len(colores))
print("¿Está azul?", "azul" in colores)
print("¿No está rojo?", "rojo" not in colores)

for color in colores:
    print("Color:", color)

for indice, color in enumerate(colores, start=1):
    print(f"{indice}. {color}")

# %% [markdown]
# ## 10. Inmutabilidad y reasignación
#
# No se puede sustituir una posición de una tupla, pero una variable sí puede
# pasar a referirse a otra tupla.

# %%
coordenadas = (10, 20)
# coordenadas[0] = 99  # TypeError: las tuplas son inmutables.
# del coordenadas[0]  # TypeError: no se puede borrar una posición.

original = coordenadas
coordenadas = (30, 40)

print("Tupla original:", original)
print("Nueva referencia:", coordenadas)

# %% [markdown]
# ## 11. Concatenar y repetir
#
# Los operadores + y * crean nuevas tuplas; no cambian las originales.

# %%
inicio = (1, 2)
final = (3, 4)

completa = inicio + final
repetida = ("Python", "es") * 2
version_siguiente = (3, 12) + (13,)

print("Concatenada:", completa)
print("Repetida:", repetida)
print("Con una versión más:", version_siguiente)
print("Inicio sin cambios:", inicio)

# Error intencionado, se deja comentado: (3, 12) + (13)

# %% [markdown]
# ## 12. Una tupla puede contener objetos mutables
#
# La tupla no puede cambiar qué objeto ocupa una posición, pero una lista que
# esté dentro sí puede cambiar internamente.

# %%
configuracion = ("desarrollo", ["Python", "pytest"])

# configuracion[1] = ["Python", "pytest", "ruff"]  # TypeError.
configuracion[1].append("ruff")

print("Configuración:", configuracion)

# Pregunta: ¿la tupla ha cambiado de lista o ha cambiado el contenido de la lista?

# %% [markdown]
# ## 13. Comparar y ordenar tuplas
#
# Las tuplas se comparan elemento a elemento. sorted() devuelve una lista nueva.

# %%
print("¿Son iguales?", (1, 2, 3) == (1, 2, 3))
print("¿Cambia el orden?", (1, 2, 3) == (1, 3, 2))
print("Comparación lexicográfica:", (1, 2) < (1, 3))

alumnos = ((2, "Luis"), (1, "Ana"), (3, "Marta"))
ordenados = sorted(alumnos)

print("Original:", alumnos)
print("Ordenados como lista:", ordenados)
print("Ordenados como tupla:", tuple(ordenados))

# %% [markdown]
# ## 14. count(), index() e in
#
# count() cuenta apariciones. index() devuelve la primera posición y produce
# ValueError si no encuentra el elemento.

# %%
notas = (5, 7, 5, 8, 5, 10)

print("Veces que aparece 5:", notas.count(5))
print("Posición del primer 8:", notas.index(8))

if 4 in notas:
    print("Posición del 4:", notas.index(4))
else:
    print("La nota 4 no aparece.")

# Esta línea produciría ValueError:
# print(notas.index(4))

# %% [markdown]
# ## 15. Operaciones agregadas
#
# len(), min(), max(), sum(), all() y any() también trabajan con tuplas.

# %%
notas = (5, 7, 8, 10)

print("Número de notas:", len(notas))
print("Mínima:", min(notas))
print("Máxima:", max(notas))
print("Suma:", sum(notas))
print("Media:", sum(notas) / len(notas))
print("¿Todas aprobadas?", all(nota >= 5 for nota in notas))
print("¿Hay alguna matrícula?", any(nota == 10 for nota in notas))

notas_vacias = ()
if notas_vacias:
    print("Media vacía:", sum(notas_vacias) / len(notas_vacias))
else:
    print("No se puede calcular la media de una tupla vacía.")

# %% [markdown]
# ## 16. Desempaquetado básico
#
# El número de variables debe coincidir con el número de elementos.

# %%
fecha = (2026, 11, 18)
año, mes, día = fecha

print("Año:", año)
print("Mes:", mes)
print("Día:", día)

# Estas asignaciones producirían ValueError:
# primero, segundo = (1, 2, 3)
# primero, segundo, tercero = (1, 2)

# %% [markdown]
# ## 17. Desempaquetado extendido con *
#
# La variable precedida por * recoge varios elementos en una lista.

# %%
numeros = (1, 2, 3, 4, 5)
primero, *resto = numeros
primero, *intermedios, ultimo = numeros

print("Primero:", primero)
print("Intermedios:", intermedios)
print("Último:", ultimo)
print("Tipo de resto:", type(resto))

nombre, _, ciudad = ("Ana", 20, "Cádiz")
print("Nombre y ciudad:", nombre, ciudad)

# %% [markdown]
# ## 18. Desempaquetar durante un recorrido
#
# Si cada elemento es una tupla con dos valores, el for puede desempaquetarlo.

# %%
puntos = ((0, 0), (3, 4), (5, 12))

for x, y in puntos:
    print(f"x={x}, y={y}")

nombres = ("Ana", "Luis", "Marta")
edades = (20, 21, 19)

for nombre, edad in zip(nombres, edades):
    print(f"{nombre}: {edad} años")

# %% [markdown]
# ## 19. Devolver varios valores desde una función
#
# Los valores separados por comas de un return se empaquetan en una tupla.

# %%
def dividir(dividendo, divisor):
    return dividendo // divisor, dividendo % divisor


cociente, resto = dividir(10, 3)
print("Cociente:", cociente)
print("Resto:", resto)

# Punto de ejecución: prueba la función con 17 y 5.

# %% [markdown]
# ## 20. Tuplas como claves compuestas
#
# Una tupla de elementos inmutables puede utilizarse como clave de un
# diccionario. Es útil para coordenadas o combinaciones de varios campos.

# %%
tablero = {
    (0, 0): "origen",
    (0, 1): "pieza blanca",
    (1, 0): "pieza negra",
}

print("Contenido de (0, 1):", tablero[(0, 1)])
print("¿Existe (2, 2)?", (2, 2) in tablero)

clave_valida = ("DAW", 3)
clave_no_valida = ("DAW", [3])
tablero[clave_valida] = "casilla"
print("Clave añadida:", tablero[clave_valida])

# tablero[clave_no_valida] = "casilla"  # TypeError: contiene una lista.

# %% [markdown]
# ## 21. Registros con namedtuple
#
# namedtuple ofrece nombres de campo para un registro pequeño sin perder la
# semántica de tupla.

# %%
from collections import namedtuple

Persona = namedtuple("Persona", ["nombre", "edad", "ciudad"])
ana = Persona("Ana", 20, "Cádiz")

print("Nombre:", ana.nombre)
print("Edad:", ana.edad)
print("Ciudad por índice:", ana[2])
print("Desempaquetada:", tuple(ana))

actualizada = ana._replace(edad=21)
print("Original:", ana)
print("Nueva instancia:", actualizada)
print("Como diccionario:", ana._asdict())

# ana.edad = 21  # AttributeError: los campos no se asignan directamente.

# %% [markdown]
# ## 22. Aplicación: coordenadas y distancia
#
# Una coordenada es un buen ejemplo de dato fijo. El desempaquetado hace
# explícito qué representa cada posición.

# %%
from math import sqrt


def distancia_al_origen(punto):
    x, y = punto
    return sqrt(x**2 + y**2)


puntos = ((0, 0), (3, 4), (5, 12))

for punto in puntos:
    print(f"{punto}: {distancia_al_origen(punto)}")

# %% [markdown]
# ## 23. Aplicación: fecha como clave
#
# Una tupla puede representar una fecha estable y servir como clave compuesta.

# %%
temperaturas = {
    (2026, 11, 17): 18.5,
    (2026, 11, 18): 19.0,
}

fecha_consulta = (2026, 11, 18)
año, mes, día = fecha_consulta
print(f"Temperatura del {día}/{mes}/{año}: {temperaturas[fecha_consulta]} ºC")

# Punto de ejecución: consulta una fecha que no esté en el diccionario y
# comprueba antes con `if fecha in temperaturas`.

# %% [markdown]
# ## 24. Aplicación: resumen calculado
#
# La función devuelve tres datos relacionados y el llamador los desempaqueta.

# %%
def resumen(numeros):
    if not numeros:
        return None
    return min(numeros), max(numeros), sum(numeros) / len(numeros)


minimo, maximo, media = resumen((4, 7, 10, 9))
print(f"Mínimo: {minimo}; máximo: {maximo}; media: {media}")

resultado_vacio = resumen(())
print("Resumen vacío:", resultado_vacio)

# %% [markdown]
# ## 25. Actividades para continuar
#
# Resuelve estos ejercicios en nuevas celdas:
#
# 1. Crea una función que reciba una fecha `(año, mes, día)` y devuelva un texto
#    formateado mediante desempaquetado.
# 2. Representa tres puntos como tuplas y calcula cuál está más lejos del
#    origen. No cambies las tuplas originales.
# 3. Crea una función que reciba una tupla de notas y devuelva mínimo, máximo,
#    media y número de aprobados. Prueba también la tupla vacía.
# 4. Construye un diccionario de casillas usando coordenadas `(fila, columna)`
#    y explica por qué una lista no puede ser clave.
# 5. Decide si usarías lista, tupla o `namedtuple` para representar una tarea,
#    una fecha y una persona. Justifica cada elección.
# 6. Prueba qué ocurre al intentar desempaquetar una tupla con demasiadas o muy
#    pocas variables y escribe el tipo de excepción.
