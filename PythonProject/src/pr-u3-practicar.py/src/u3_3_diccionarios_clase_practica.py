# %% [markdown]
# # UD 3.3 — Diccionarios en Python
#
# Archivo preparado para trabajar con celdas # %% desde el IDE.
# Encima de cada celda aparecerá Run Cell.
#
# Dinámica: explicar los comentarios, pedir una predicción, ejecutar la celda,
# observar la salida y modificar algún valor.

# %% [markdown]
# ## 1. Un diccionario relaciona una clave con un valor
#
# Una lista se consulta mediante una posición. Un diccionario se consulta
# mediante una clave con significado.

# %%
colores = ["azul", "blanco", "negro"]
precios = {"pan": 1.20, "leche": 0.95}

print("Segundo color:", colores[1])
print("Precio del pan:", precios["pan"])
print("Tipo de precios:", type(precios))

# Antes de ejecutar: ¿qué diferencia hay entre colores[1] y precios["pan"]?

# %% [markdown]
# ## 2. Claves y valores
#
# Cada entrada tiene una clave única y un valor asociado. Las claves deben ser
# hashables; los valores pueden ser listas, diccionarios u otros objetos.

# %%
datos = {
    42: "código numérico",
    "usuario": "ana",
    (2026, 11, 18): "fecha",
}

for clave, valor in datos.items():
    print(f"{clave!r} -> {valor!r}")

# Estas claves no son válidas porque son mutables:
# {[1, 2]: "lista"}
# {{"a": 1}: "diccionario"}

# %% [markdown]
# ## 3. Crear diccionarios
#
# La forma habitual usa llaves y pares `clave: valor`. `{}` crea un diccionario
# vacío; no crea un conjunto vacío.

# %%
alumno = {
    "nombre": "Ana",
    "edad": 20,
    "ciclo": "DAW",
}

diccionario_vacio = {}
otro_vacio = dict()
mezcla = {1: "uno", "dos": 2, (3,): "tres"}

print("Alumno:", alumno)
print("Vacío:", diccionario_vacio)
print("Otro vacío:", otro_vacio)
print("Claves mezcladas:", mezcla)

# %% [markdown]
# ## 4. Construir con dict()
#
# dict() acepta otro diccionario, argumentos nombrados, parejas o dos
# iterables combinados con zip().

# %%
d1 = dict({"uno": 1, "dos": 2})
d2 = dict(uno=1, dos=2)
d3 = dict([("uno", 1), ("dos", 2)])

claves = ["uno", "dos", "tres"]
valores = [1, 2, 3]
d4 = dict(zip(claves, valores))

print("Desde diccionario:", d1)
print("Con argumentos:", d2)
print("Desde parejas:", d3)
print("Con zip():", d4)

# %% [markdown]
# ## 5. Las claves son únicas
#
# Si una clave aparece varias veces, conserva el último valor asignado. La
# asignación posterior también sustituye el valor anterior sin producir error.

# %%
estados = dict([
    ("pedido", "pendiente"),
    ("pedido", "en curso"),
])
print("Estado final:", estados)

persona = {"nombre": "Ana", "edad": 20}
persona["edad"] = 21
persona["ciudad"] = "Cádiz"
print("Persona actualizada:", persona)

# Caso peculiar: 1 y True comparan como iguales y no deben mezclarse como claves.
claves_parecidas = {1: "entero", True: "booleano"}
print("Claves 1 y True:", claves_parecidas)

# %% [markdown]
# ## 6. Comprensiones y fromkeys()
#
# Una comprensión crea un diccionario nuevo. fromkeys() es útil para valores
# iniciales inmutables, pero puede compartir un objeto mutable.

# %%
cuadrados = {numero: numero**2 for numero in range(5)}
pares = {
    numero: numero**2
    for numero in range(10)
    if numero % 2 == 0
}

print("Cuadrados:", cuadrados)
print("Cuadrados pares:", pares)

campos = ["nombre", "email", "telefono"]
registro = dict.fromkeys(campos, "pendiente")
print("Registro inicial:", registro)

incorrecto = dict.fromkeys(["errores", "avisos"], [])
incorrecto["errores"].append("Falta el nombre")
print("Listas compartidas:", incorrecto)

correcto = {campo: [] for campo in ["errores", "avisos"]}
correcto["errores"].append("Falta el nombre")
print("Listas independientes:", correcto)

# %% [markdown]
# ## 7. Consultar con corchetes y get()
#
# d[clave] es adecuado cuando la clave debería existir. get() permite tratar
# una ausencia sin lanzar KeyError.

# %%
precios = {"pan": 1.20, "leche": 0.95}

print("Precio del pan:", precios["pan"])
print("Precio del café:", precios.get("cafe"))
print("Precio por defecto:", precios.get("cafe", 0.0))

# Esta línea produciría KeyError:
# print(precios["cafe"])

# %% [markdown]
# ## 8. in comprueba claves, no valores
#
# Para buscar una clave usamos `clave in diccionario`. Para buscar un valor,
# utilizamos `values()`; para buscar un par, `items()`.

# %%
alumno = {"nombre": "Ana", "edad": 20}

print("¿Existe nombre?", "nombre" in alumno)
print("¿Existe email?", "email" not in alumno)
print("¿Está Ana entre las claves?", "Ana" in alumno)
print("¿Está Ana entre los valores?", "Ana" in alumno.values())
print("¿Está el par nombre/Ana?", ("nombre", "Ana") in alumno.items())

# %% [markdown]
# ## 9. Añadir, actualizar y usar setdefault()
#
# La asignación añade una clave nueva o sustituye la existente. setdefault()
# solo crea la clave si todavía no existe.

# %%
persona = {"nombre": "Ana", "edad": 20}
persona["ciudad"] = "Cádiz"
persona["edad"] = 21

print("Persona:", persona)
print("Nombre conservado:", persona.setdefault("nombre", "Luis"))
print("Email creado:", persona.setdefault("email", "ana@example.com"))
print("Persona final:", persona)

grupos = {}
for nombre, curso in [("Ana", "DAW"), ("Luis", "ASIR"), ("Marta", "DAW")]:
    grupos.setdefault(curso, []).append(nombre)

print("Grupos:", grupos)

# %% [markdown]
# ## 10. Actualizar varios pares
#
# update() añade o sustituye varias claves. Desde Python 3.9, `|` crea otro
# diccionario y `|=` actualiza el primero.

# %%
persona = {"nombre": "Ana", "edad": 20}
persona.update({"ciudad": "Cádiz", "edad": 21})
persona.update(email="ana@example.com")
persona.update([("pais", "España")])
print("Con update():", persona)

base = {"idioma": "es", "tema": "claro"}
personalizacion = {"tema": "oscuro", "fuente": "grande"}

configuracion = base | personalizacion
base |= personalizacion

print("Nueva configuración:", configuracion)
print("Base modificada:", base)

# %% [markdown]
# ## 11. Eliminar con del, pop(), popitem() y clear()
#
# La operación depende de si conocemos la clave y de si necesitamos recuperar
# el valor eliminado.

# %%
datos = {"uno": 1, "dos": 2, "tres": 3, "cuatro": 4}

valor = datos.pop("uno")
print("Valor extraído:", valor)

valor_inexistente = datos.pop("cinco", 0)
print("Valor por defecto:", valor_inexistente)

ultimo_par = datos.popitem()
print("Último par:", ultimo_par)

del datos["tres"]
print("Después de del:", datos)

# del datos["cinco"]  # KeyError: la clave no existe.
datos.clear()
print("Después de clear():", datos)

# %% [markdown]
# ## 12. Alias, copia superficial y copia profunda
#
# Una asignación crea un alias. copy() separa el diccionario exterior, pero no
# los objetos mutables que haya dentro. deepcopy() separa todos los niveles.

# %%
from copy import deepcopy

original = {"nombre": "Ana", "roles": ["alumna"]}
alias = original
copia = original.copy()

alias["nombre"] = "Luis"
copia["nombre"] = "Marta"
copia["roles"].append("delegada")

print("Original tras alias y copia:", original)
print("Alias:", alias)
print("Copia superficial:", copia)

original_profundo = {"roles": ["alumna"]}
copia_profunda = deepcopy(original_profundo)
copia_profunda["roles"].append("delegada")

print("Original profundo:", original_profundo)
print("Copia profunda:", copia_profunda)

# %% [markdown]
# ## 13. Recorrer claves, valores y pares
#
# Un for directo recorre las claves. keys(), values() e items() expresan qué
# parte del diccionario necesitamos.

# %%
notas = {"Ana": 8, "Luis": 6, "Marta": 9}

print("Número de alumnos:", len(notas))

for nombre in notas:
    print("Clave:", nombre)

for nota in notas.values():
    print("Valor:", nota)

for nombre, nota in notas.items():
    print(f"{nombre}: {nota}")

# %% [markdown]
# ## 14. Las vistas son dinámicas
#
# keys(), values() e items() devuelven objetos vista, no listas. Reflejan los
# cambios posteriores del diccionario.

# %%
datos = {"uno": 1, "dos": 2}
claves = datos.keys()
valores = datos.values()
pares = datos.items()

print("Tipos:", type(claves), type(valores), type(pares))
print("Claves iniciales:", list(claves))

datos["tres"] = 3
print("Claves actualizadas:", list(claves))
print("Valores actualizados:", list(valores))
print("Pares actualizados:", list(pares))

# %% [markdown]
# ## 15. Ordenar una presentación sin modificar el diccionario
#
# sorted() produce una lista nueva. Podemos ordenar por clave o indicar key para
# ordenar por el valor de cada pareja.

# %%
notas = {"Marta": 9, "Ana": 8, "Luis": 6}

print("Por nombre:")
for nombre, nota in sorted(notas.items()):
    print(f"{nombre}: {nota}")

por_nota = sorted(notas.items(), key=lambda par: par[1], reverse=True)
print("Por nota:", por_nota)
print("Diccionario original:", notas)

# %% [markdown]
# ## 16. Operaciones agregadas
#
# sum(), min(), max(), all() y any() permiten resumir los valores. Hay que
# tratar el caso vacío antes de calcular medias, mínimos o máximos.

# %%
notas = {"Ana": 8, "Luis": 6, "Marta": 9}

total = sum(notas.values())
media = total / len(notas)
print("Total:", total)
print("Media:", media)
print("Mínima:", min(notas.values()))
print("Máxima:", max(notas.values()))
print("¿Todas aprobadas?", all(nota >= 5 for nota in notas.values()))
print("¿Hay alguna matrícula?", any(nota == 10 for nota in notas.values()))

notas_vacias = {}
if notas_vacias:
    print(sum(notas_vacias.values()) / len(notas_vacias))
else:
    print("No se puede calcular la media de un diccionario vacío.")

# %% [markdown]
# ## 17. Filtrar y transformar con comprensiones
#
# Una comprensión crea un diccionario nuevo y no modifica el original.

# %%
notas = {"Ana": 8, "Luis": 4, "Marta": 9, "Irene": 5}

aprobadas = {
    nombre: nota
    for nombre, nota in notas.items()
    if nota >= 5
}
notas_sobre_diez = {
    nombre: nota * 1.1
    for nombre, nota in notas.items()
}

print("Original:", notas)
print("Aprobadas:", aprobadas)
print("Notas transformadas:", notas_sobre_diez)

# %% [markdown]
# ## 18. Diccionarios anidados
#
# Un valor puede ser otro diccionario. Cada nivel se consulta con sus propios
# corchetes y puede necesitar una comprobación.

# %%
estudiantes = {
    "A001": {"nombre": "Ana", "edad": 20, "curso": "DAW"},
    "A002": {"nombre": "Luis", "edad": 21, "curso": "ASIR"},
}

print("Nombre de A001:", estudiantes["A001"]["nombre"])
estudiantes["A001"]["edad"] = 21
estudiantes["A002"]["email"] = "luis@example.com"

codigo = "A003"
estudiante = estudiantes.get(codigo)
if estudiante is None:
    print("No existe", codigo)
else:
    print(estudiante.get("email", "Sin correo"))

print("Estudiantes:", estudiantes)

# %% [markdown]
# ## 19. No cambiar el tamaño durante un recorrido
#
# Añadir o eliminar claves mientras se recorre directamente el diccionario
# puede producir RuntimeError. Es más seguro crear otro diccionario o recoger
# antes las claves que vamos a eliminar.

# %%
datos = {"a": 1, "b": 2, "c": 3}

sin_dos = {
    clave: valor
    for clave, valor in datos.items()
    if valor != 2
}
print("Sin el valor 2:", sin_dos)

claves_a_borrar = [
    clave
    for clave, valor in datos.items()
    if valor == 2
]
for clave in claves_a_borrar:
    del datos[clave]
print("Original después de borrar con seguridad:", datos)

# %% [markdown]
# ## 20. defaultdict para agrupar
#
# defaultdict crea automáticamente un valor inicial cuando falta una clave.
# Es útil para agrupar o acumular sin escribir tantas comprobaciones.

# %%
from collections import defaultdict

frecuencias = defaultdict(int)
for palabra in ["python", "dict", "python", "lista"]:
    frecuencias[palabra] += 1

grupos = defaultdict(list)
for nombre, curso in [("Ana", "DAW"), ("Luis", "ASIR"), ("Marta", "DAW")]:
    grupos[curso].append(nombre)

print("Frecuencias:", dict(frecuencias))
print("Grupos:", dict(grupos))

# %% [markdown]
# ## 21. Counter para contar
#
# Counter es un diccionario especializado en contar elementos hashables.

# %%
from collections import Counter

palabras = ["python", "dict", "python", "lista", "python", "dict"]
contador = Counter(palabras)

print("Python:", contador["python"])
print("Palabra ausente:", contador["tupla"])
print("Más frecuentes:", contador.most_common(2))

# %% [markdown]
# ## 22. Aplicación: inventario de una tienda
#
# El código del producto identifica un registro. El valor es otro diccionario
# con nombre, precio y unidades.

# %%
inventario = {
    "T01": {"nombre": "Teclado", "precio": 24.90, "unidades": 3},
    "M01": {"nombre": "Ratón", "precio": 12.50, "unidades": 8},
    "P01": {"nombre": "Alfombrilla", "precio": 7.90, "unidades": 0},
}


def mostrar_producto(inventario, codigo):
    producto = inventario.get(codigo)
    if producto is None:
        print("Producto no encontrado:", codigo)
        return
    print(f"{producto['nombre']}: {producto['unidades']} unidades")


def recibir(inventario, codigo, unidades):
    producto = inventario.get(codigo)
    if producto is None or unidades <= 0:
        return False
    producto["unidades"] += unidades
    return True


def vender(inventario, codigo, unidades):
    producto = inventario.get(codigo)
    if producto is None or unidades <= 0:
        return False
    if producto["unidades"] < unidades:
        return False
    producto["unidades"] -= unidades
    return True


mostrar_producto(inventario, "T01")
print("Entrada registrada:", recibir(inventario, "P01", 5))
print("Venta registrada:", vender(inventario, "M01", 2))
print("Venta de alfombrillas:", vender(inventario, "P01", 5))
print("Venta imposible:", vender(inventario, "M01", 100))
mostrar_producto(inventario, "P01")

# %% [markdown]
# ## 23. Calcular y filtrar el inventario

# %%
def valor_total(inventario):
    return sum(
        producto["precio"] * producto["unidades"]
        for producto in inventario.values()
    )


def sin_stock(inventario):
    return {
        codigo: producto["nombre"]
        for codigo, producto in inventario.items()
        if producto["unidades"] == 0
    }


print(f"Valor total: {valor_total(inventario):.2f} €")
print("Sin stock:", sin_stock(inventario))

# %% [markdown]
# ## 24. Depurar sin imprimirlo todo
#
# Cuando una estructura crece, conviene observar tamaño, algunas claves, tipos
# y condiciones concretas.

# %%
print("Número de productos:", len(inventario))
print("Primeras claves:", list(inventario)[:2])
primer_producto = next(iter(inventario.values()))
print("Tipo del primer valor:", type(primer_producto).__name__)
print(
    "Stock válido:",
    all(producto["unidades"] >= 0 for producto in inventario.values()),
)

# %% [markdown]
# ## 25. Actividades para continuar
#
# Resuelve estos ejercicios en nuevas celdas:
#
# 1. Crea una agenda que relacione nombres con teléfonos y permita consultar un
#    nombre inexistente sin producir KeyError.
# 2. Cuenta las palabras de una frase usando un diccionario normal y compara el
#    resultado con Counter.
# 3. Amplía el inventario para modificar precios, listar productos con stock
#    bajo y calcular el valor de cada categoría.
# 4. Añade una función que registre una venta y devuelva un mensaje distinto si
#    falta el producto, si las unidades no son válidas o si no hay stock.
# 5. Elimina del inventario los productos sin stock sin cambiar el tamaño del
#    diccionario durante el recorrido.
# 6. Decide cuándo usarías dict, defaultdict o Counter y justifica cada elección.
