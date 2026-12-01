# %% [markdown]
# # UD 3.4 — Conjuntos en Python
#
# Archivo preparado para trabajar con celdas # %% desde el IDE.
# Encima de cada celda aparecerá Run Cell.
#
# Dinámica: explicar los comentarios, pedir una predicción, ejecutar la celda,
# observar la salida y modificar algún dato.

# %% [markdown]
# ## 1. Un conjunto guarda elementos únicos
#
# Una lista conserva el orden y las repeticiones. Un conjunto representa
# elementos únicos y está pensado para preguntar si algo pertenece a un grupo.

# %%
usuarios = ["ana", "bruno", "ana", "carla", "bruno"]
usuarios_unicos = set(usuarios)

print("Lista original:", usuarios)
print("Conjunto:", sorted(usuarios_unicos))
print("Elementos únicos:", len(usuarios_unicos))

# Antes de ejecutar: ¿cuántas veces aparecerá "ana" en el conjunto?

# %% [markdown]
# ## 2. Crear conjuntos y el conjunto vacío
#
# Un conjunto con elementos se escribe entre llaves. Para crear un conjunto
# vacío hay que usar `set()`: `{}` representa un diccionario vacío.

# %%
colores = {"rojo", "verde", "azul", "rojo"}
conjunto_vacio = set()
diccionario_vacio = {}

print("Colores:", sorted(colores))
print("Conjunto vacío:", conjunto_vacio)
print("Tipo de {}:", type(diccionario_vacio).__name__)
print("Tipo de set():", type(conjunto_vacio).__name__)

# %% [markdown]
# ## 3. Construir con set()
#
# `set()` acepta cualquier iterable. Al recibir una cadena, cada carácter se
# convierte en un posible elemento y las repeticiones desaparecen.

# %%
numeros = set([3, 5, 6, 1, 5, 3])
letras = set("Hola Python")
desde_rango = set(range(1, 6))

print("Números únicos:", sorted(numeros))
print("Letras únicas:", sorted(letras))
print("Desde range():", sorted(desde_rango))

# %% [markdown]
# ## 4. Elementos hashables
#
# Los elementos de un conjunto deben ser *hashables*. Los números, las cadenas
# y las tuplas de elementos hashables sí pueden formar parte de un `set`.
# Las listas y los diccionarios son mutables y no pueden añadirse directamente.

# %%
elementos = {
    10,
    "Python",
    ("DAW", 3),
}

print("Elementos válidos:", elementos)

# Estas líneas producirían TypeError y se dejan comentadas:
# elementos.add([1, 2])
# elementos.add({"nombre": "Ana"})

# Para guardar una colección inmutable como elemento usaremos frozenset.

# %% [markdown]
# ## 5. `set` y `frozenset`
#
# `set` es mutable: su contenido puede cambiar. `frozenset` es inmutable y,
# además, puede utilizarse como clave de diccionario o como elemento de otro
# conjunto.

# %%
permisos = {"leer", "escribir"}
permisos_fijos = frozenset({"leer", "escribir"})

permisos.add("ejecutar")
print("Set modificable:", sorted(permisos))
print("Frozenset:", sorted(permisos_fijos))

# permisos_fijos.add("borrar")  # AttributeError: no se puede modificar.

combinaciones = {
    frozenset({"leer", "escribir"}),
    frozenset({"leer"}),
}
print("Combinaciones permitidas:", [sorted(grupo) for grupo in combinaciones])

# %% [markdown]
# ## 6. Pertenencia, longitud y recorrido
#
# Un conjunto no tiene índices. La operación principal es comprobar pertenencia
# con `in`; también podemos conocer su tamaño y recorrer sus elementos.

# %%
colores = {"azul", "blanco", "negro"}

print("¿Está azul?", "azul" in colores)
print("¿Está rojo?", "rojo" in colores)
print("¿No está rojo?", "rojo" not in colores)
print("Número de colores:", len(colores))

for color in sorted(colores):
    print("Color:", color)

# colores[0]  # TypeError: un set no se puede indexar.

# %% [markdown]
# ## 7. No dependas del orden
#
# El orden en el que se muestra un `set` no forma parte del contrato que debe
# usar el programa. Si necesitamos presentar los datos ordenados, ordenamos una
# copia con `sorted()`.

# %%
datos = {"zeta", "alfa", "beta"}

print("Conjunto para operar:", datos)
print("Lista ordenada para mostrar:", sorted(datos))

# %% [markdown]
# ## 8. Añadir uno o varios elementos
#
# `add()` incorpora un elemento. `update()` incorpora los elementos de uno o
# varios iterables. Ambos modifican el conjunto y devuelven `None`.

# %%
lenguajes = {"Python", "Kotlin"}
resultado_add = lenguajes.add("Java")
resultado_update = lenguajes.update(["Go", "Rust"], {"Python", "C#"})

print("Lenguajes:", sorted(lenguajes))
print("Resultado de add():", resultado_add)
print("Resultado de update():", resultado_update)

# Atención: update("PHP") añade P, H y cada carácter distinto, no la palabra.
caracteres = set()
caracteres.update("PHP")
print("Caracteres añadidos desde una cadena:", sorted(caracteres))

# %% [markdown]
# ## 9. Eliminar con `remove()` y `discard()`
#
# Los dos métodos eliminan un elemento. `remove()` lanza `KeyError` si no está;
# `discard()` no produce error cuando la ausencia es esperable.

# %%
frutas = {"manzana", "pera", "plátano"}

frutas.remove("pera")
frutas.discard("naranja")
print("Después de eliminar:", sorted(frutas))

# frutas.remove("naranja")  # KeyError: no existe.

# %% [markdown]
# ## 10. `pop()` y `clear()`
#
# `pop()` elimina y devuelve un elemento arbitrario. Como un conjunto no tiene
# posiciones, no debemos tratarlo como «el primero» o «el último». `clear()` lo
# vacía por completo.

# %%
pendientes = {"analizar", "programar", "probar"}
extraida = pendientes.pop()

print("Elemento extraído, cualquiera es válido:", extraida)
print("Pendientes restantes:", sorted(pendientes))

pendientes.clear()
print("Después de clear():", pendientes)

# %% [markdown]
# ## 11. Alias y copias
#
# `alias = original` apunta al mismo conjunto. `copy()` crea otro conjunto
# independiente.

# %%
original = {"Python", "Kotlin"}
alias = original
copia = original.copy()

alias.add("Java")
copia.add("Go")

print("Original:", sorted(original))
print("Alias:", sorted(alias))
print("Copia:", sorted(copia))

# El alias comparte los cambios; la copia no.

# %% [markdown]
# ## 12. Unión e intersección
#
# La unión reúne los elementos de los dos conjuntos (`|`). La intersección
# conserva solo los elementos comunes (`&`). Estas operaciones crean conjuntos
# nuevos y no modifican los originales.

# %%
python = {"ana", "bruno", "carla"}
kotlin = {"bruno", "carla", "diego"}

todos = python | kotlin
comunes = python & kotlin

print("Alumnado de ambos cursos:", sorted(todos))
print("En los dos cursos:", sorted(comunes))
print("Python sin modificar:", sorted(python))

# %% [markdown]
# ## 13. Diferencia y diferencia simétrica
#
# La diferencia (`-`) conserva lo que está en el primer conjunto pero no en el
# segundo. La diferencia simétrica (`^`) conserva lo que aparece en uno solo de
# los dos conjuntos.

# %%
solo_python = python - kotlin
solo_kotlin = kotlin - python
exclusivos = python ^ kotlin

print("Solo en Python:", sorted(solo_python))
print("Solo en Kotlin:", sorted(solo_kotlin))
print("Exclusivos de un curso:", sorted(exclusivos))

# El orden importa en la diferencia: python - kotlin no es kotlin - python.

# %% [markdown]
# ## 14. Los métodos de operaciones
#
# Los métodos expresan las mismas operaciones con palabras y aceptan otros
# iterables como argumento.

# %%
servidores = {"web01", "db01", "cache01"}
servidores_nuevos = ["web01", "api01"]

print("Unión:", sorted(servidores.union(servidores_nuevos)))
print("Comunes:", sorted(servidores.intersection(servidores_nuevos)))
print("Solo antiguos:", sorted(servidores.difference(servidores_nuevos)))
print(
    "Exclusivos:",
    sorted(servidores.symmetric_difference(servidores_nuevos)),
)

# %% [markdown]
# ## 15. Operaciones que modifican el conjunto
#
# Las variantes acabadas en `_update` modifican el conjunto de la izquierda y
# devuelven `None`. Conviene distinguirlas de `|`, `&`, `-` y `^`, que crean otro.

# %%
permitidos = {"leer", "escribir", "ejecutar"}
solicitados = {"leer", "ejecutar", "borrar"}

interseccion = permitidos.copy()
interseccion.intersection_update(solicitados)

diferencia = permitidos.copy()
diferencia.difference_update(solicitados)

exclusivos = permitidos.copy()
exclusivos.symmetric_difference_update(solicitados)

print("Tras intersection_update():", sorted(interseccion))
print("Tras difference_update():", sorted(diferencia))
print("Tras symmetric_difference_update():", sorted(exclusivos))
print("Original conservado:", sorted(permitidos))

# %% [markdown]
# ## 16. Inclusión y conjuntos disjuntos
#
# `issubset()` comprueba si todos los elementos están incluidos; `issuperset()`
# comprueba la relación inversa. `isdisjoint()` indica si no hay elementos
# comunes.

# %%
temario = {"variables", "listas", "tuplas", "conjuntos"}
basicos = {"variables", "listas"}
avanzado = {"clases", "módulos"}

print("¿Básicos está incluido?:", basicos.issubset(temario))
print("¿Temario contiene básicos?:", temario.issuperset(basicos))
print("¿Temario y avanzado son disjuntos?:", temario.isdisjoint(avanzado))
print("¿Básicos es subconjunto propio?:", basicos < temario)

# También se puede escribir: basicos <= temario y temario >= basicos.

# %% [markdown]
# ## 17. Comprensiones de conjuntos
#
# Una comprensión crea un conjunto nuevo aplicando una expresión y, si hace
# falta, un filtro. Los duplicados resultantes también desaparecen.

# %%
cuadrados = {numero**2 for numero in range(6)}
pares = {numero for numero in range(10) if numero % 2 == 0}
iniciales = {nombre[0].upper() for nombre in ["ana", "alba", "bruno"]}

print("Cuadrados:", sorted(cuadrados))
print("Pares:", sorted(pares))
print("Iniciales únicas:", sorted(iniciales))

# %% [markdown]
# ## 18. Eliminar duplicados sin conservar el orden
#
# Convertir una lista a `set` es directo cuando solo importa la unicidad. Si el
# orden de primera aparición importa, `dict.fromkeys()` es una alternativa.

# %%
ids = [1001, 1002, 1001, 1003, 1002]
ids_unicos = set(ids)
ids_en_orden = list(dict.fromkeys(ids))

print("IDs únicos:", sorted(ids_unicos))
print("IDs únicos en orden de aparición:", ids_en_orden)

# %% [markdown]
# ## 19. Aplicación: domicilios únicos
#
# Varias ventas pueden compartir domicilio. El conjunto evita procesar dos veces
# la misma dirección.

# %%
ventas = [
    ("Nuria Costa", 5, 12780.78, "Calle Las Flores 355"),
    ("Jorge Russo", 7, 699.00, "Mirasol 218"),
    ("Nuria Costa", 7, 532.90, "Calle Las Flores 355"),
    ("Julián Rodríguez", 12, 5715.99, "La Mancha 761"),
    ("Jorge Russo", 15, 958.00, "Mirasol 218"),
]

domicilios = set()
for venta in ventas:
    domicilios.add(venta[3])

print("Domicilios que necesitan envío:")
for domicilio in sorted(domicilios):
    print("-", domicilio)

# %% [markdown]
# ## 20. Aplicación: comparar grupos
#
# Las operaciones de conjuntos convierten preguntas sobre grupos en expresiones
# claras: todas las personas, las repetidas y las exclusivas.

# %%
primaria = {"ana", "bruno", "carla"}
secundaria = {"bruno", "carla", "diego"}

print("Todas las personas:", sorted(primaria | secundaria))
print("En ambos niveles:", sorted(primaria & secundaria))
print("Solo en primaria:", sorted(primaria - secundaria))
print("Solo en secundaria:", sorted(secundaria - primaria))

# %% [markdown]
# ## 21. Aplicación: comprobar permisos
#
# `issubset()` permite comprobar si los permisos de una persona incluyen todos
# los permisos requeridos. La diferencia muestra exactamente qué falta.

# %%
def comprobar_permisos(requeridos, disponibles):
    faltan = requeridos - disponibles
    return disponibles.issuperset(requeridos), faltan


permisos_requeridos = {"leer", "escribir", "ejecutar"}
permisos_ana = {"leer", "escribir"}
permisos_luis = {"leer", "escribir", "ejecutar", "administrar"}

for nombre, permisos in [("Ana", permisos_ana), ("Luis", permisos_luis)]:
    tiene_acceso, faltan = comprobar_permisos(
        permisos_requeridos,
        permisos,
    )
    print(f"{nombre}: acceso={tiene_acceso}, faltan={sorted(faltan)}")

# %% [markdown]
# ## 22. Aplicación: validar identificadores
#
# Si la longitud de una lista es distinta de la longitud del conjunto, había
# elementos repetidos. Así podemos validar una entrada antes de guardarla.

# %%
def tiene_duplicados(valores):
    return len(valores) != len(set(valores))


ids_correctos = [1001, 1002, 1003]
ids_repetidos = [1001, 1002, 1002, 1003]

print("IDs correctos:", not tiene_duplicados(ids_correctos))
print("IDs repetidos:", tiene_duplicados(ids_repetidos))

# %% [markdown]
# ## 23. Aplicación: validar una fila de Sudoku
#
# Una fila válida debe contener nueve valores, todos entre 1 y 9, y no repetir
# ningún número. El conjunto facilita las dos comprobaciones de unicidad y rango.

# %%
def fila_sudoku_valida(fila):
    valores_validos = set(range(1, 10))
    return (
        len(fila) == 9
        and set(fila).issubset(valores_validos)
        and len(fila) == len(set(fila))
    )


fila_valida = [1, 2, 3, 4, 5, 6, 7, 8, 9]
fila_repetida = [1, 2, 3, 4, 5, 6, 7, 8, 8]

print("Fila válida:", fila_sudoku_valida(fila_valida))
print("Fila repetida:", fila_sudoku_valida(fila_repetida))

# %% [markdown]
# ## 24. Detectar cambios entre versiones
#
# La diferencia entre conjuntos permite saber qué usuarios se han añadido o
# eliminado entre dos versiones de una lista de usuarios.

# %%
usuarios_anteriores = {"ana", "bruno", "carla"}
usuarios_actuales = {"ana", "carla", "diego"}

añadidos = usuarios_actuales - usuarios_anteriores
eliminados = usuarios_anteriores - usuarios_actuales

print("Usuarios añadidos:", sorted(añadidos))
print("Usuarios eliminados:", sorted(eliminados))

# %% [markdown]
# ## 25. Modificar con seguridad durante un recorrido
#
# No conviene cambiar el tamaño de un conjunto mientras se recorre. Podemos
# recorrer una copia o construir otro conjunto con una comprensión.

# %%
numeros = {1, 2, 3, 4, 5, 6}

pares = {numero for numero in numeros if numero % 2 == 0}
print("Pares calculados sin modificar el original:", sorted(pares))
print("Original:", sorted(numeros))

impares = set()
for numero in numeros.copy():
    if numero % 2 != 0:
        impares.add(numero)
print("Impares recogidos recorriendo una copia:", sorted(impares))

# Esta forma produciría RuntimeError:
# for numero in numeros:
#     if numero % 2 != 0:
#         numeros.remove(numero)

# %% [markdown]
# ## 26. `frozenset` como clave de diccionario
#
# Como `frozenset` es inmutable y hashable, puede representar una combinación
# fija y utilizarse como clave.

# %%
tarifas = {
    frozenset({"estudiante", "mañana"}): 20.0,
    frozenset({"estudiante", "tarde"}): 18.0,
}

consulta = frozenset({"estudiante", "mañana"})
print("Tarifa consultada:", tarifas[consulta], "€")

# %% [markdown]
# ## 27. Elegir la estructura adecuada
#
# La pregunta principal orienta la elección:
#
# - `list`: necesito orden, posiciones o repeticiones.
# - `tuple`: necesito una secuencia fija.
# - `dict`: relaciono una clave con un valor.
# - `set`: necesito unicidad, pertenencia o comparar grupos.

# %%
orden_de_llegada = ["ana", "bruno", "ana"]
coordenada = (36.72, -4.42)
telefonos = {"ana": "600111222"}
usuarios = {"ana", "bruno"}

print("Lista:", orden_de_llegada)
print("Tupla:", coordenada)
print("Diccionario:", telefonos)
print("Conjunto:", sorted(usuarios))

# %% [markdown]
# ## 28. Actividades para continuar
#
# Resuelve estos ejercicios en nuevas celdas:
#
# 1. Crea un conjunto de etiquetas de una publicación y permite añadir una
#    etiqueta sin duplicarla.
# 2. Compara dos listas de asignaturas y muestra las comunes y las exclusivas.
# 3. Valida una lista de códigos y muestra los repetidos sin modificar la lista
#    original.
# 4. Amplía `comprobar_permisos()` para devolver también los permisos sobrantes.
# 5. Obtén los domicilios únicos de un nuevo conjunto de ventas y decide si el
#    orden importa.
# 6. Representa con `frozenset` varias combinaciones de permisos y guárdalas en
#    un diccionario.
# 7. Explica con un ejemplo cuándo elegirías una lista, un diccionario o un set.
