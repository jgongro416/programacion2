# %% [markdown]
# # UD 3.0 — Cadenas en Python
#
# Archivo para trabajar desde el IDE con celdas # %%.
# Encima de cada celda aparecerá Run Cell.
#
# Dinámica: explicar los comentarios, pedir una predicción, ejecutar la celda,
# observar la salida y modificar algún valor.

# %% [markdown]
# ## 1. Una cadena es una secuencia de caracteres
#
# Una cadena puede contener letras, números, espacios y símbolos.

# %%
fruta = "banana"
print("Cadena:", fruta)
print("Tipo:", type(fruta))

# Antes de pulsar Run Cell: ¿qué aparecerá?

# %% [markdown]
# ## 2. Índices
#
# Python comienza a contar en cero:
# b  a  n  a  n  a
# 0  1  2  3  4  5

# %%
fruta = "banana"
print("fruta[0] ->", fruta[0])
print("fruta[1] ->", fruta[1])
print("fruta[2] ->", fruta[2])

# Punto de ejecución: predecir fruta[3], fruta[4] y fruta[5].
print("fruta[3] ->", fruta[3])
print("fruta[4] ->", fruta[4])
print("fruta[5] ->", fruta[5])

# %% [markdown]
# ## 3. Índices negativos
#
# -1 es el último carácter y -2 el penúltimo.

# %%
fruta = "banana"
print("Último:", fruta[-1])
print("Penúltimo:", fruta[-2])
# Punto de ejecución: cambiar -1 por -3.

# %% [markdown]
# ## 4. Slicing o rebanado
#
# cadena[inicio:final] incluye el inicio y excluye el final.

# %%
frase = "Hola, Python"
print("Completa:", frase)
print("frase[0:4] ->", frase[0:4])
print("frase[6:12] ->", frase[6:12])
print("frase[:4] ->", frase[:4])
print("frase[6:] ->", frase[6:])
print("frase[-6:] ->", frase[-6:])
# Punto de ejecución: cambiar 0:4 por 0:5.

# %%
codigo = "IES-DAW-2026"
print("Código:", codigo)
print("Centro:", codigo[:3])
print("Ciclo:", codigo[4:7])
print("Año:", codigo[-4:])

# %% [markdown]
# ## 5. Inmutabilidad
#
# Una cadena no se puede modificar carácter a carácter.
# saludo[0] = "H" produciría TypeError.
# La solución es crear una cadena nueva.

# %%
saludo = "hola, mundo"
# saludo[0] = "H"  # Error intencionado.
nuevo_saludo = "H" + saludo[1:]
print("Original:", saludo)
print("Nueva:", nuevo_saludo)

# %% [markdown]
# ## 6. Operadores + y *
#
# + concatena y * repite una cadena.

# %%
nombre = "Ada"
apellido = "Lovelace"
print("Nombre:", nombre + " " + apellido)
print("Separador:", "-" * 25)
print("Repetición:", "¡Hola! " * 2)
# print("Edad: " + 20)  # Error: mezcla str e int.

# %% [markdown]
# ## 7. len(), in y comparación
#
# len() obtiene la longitud; in busca una subcadena.
# Las comparaciones distinguen mayúsculas y minúsculas.

# %%
frase = "Programar es practicar"
print("Longitud:", len(frase))
print("¿Contiene Python?", "Python" in frase)
print("¿Contiene practicar?", "practicar" in frase)
print("¿Python == python?", "Python" == "python")
print("Comparación normalizada:", "Python".lower() == "python".lower())
print("Comparación Unicode:", "PYTHON".casefold() == "python".casefold())

palabra_1 = "alumno"
palabra_2 = "profesor"
print("¿Iguales?", palabra_1 == palabra_2)
print("¿alumno va antes?", palabra_1 < palabra_2)
# Punto de ejecución: probar Programar y programar.

# %% [markdown]
# ## 8. Formato con % y format()
#
# %s representa texto y %d un entero.
# format() permite insertar valores entre llaves.
# Las f-strings son la opción habitual en código nuevo.

# %%
nombre = "Ada"
edad = 20
nota = 8.5
print("%s tiene %d años." % (nombre, edad))
print("{} ha obtenido un {}.".format(nombre, nota))
print(f"{nombre} tiene {edad} años y ha obtenido un {nota:.1f}.")
# Punto de ejecución: cambiar los tres valores.

# %% [markdown]
# ## 9. Recorrer con while

# %%
palabra = "banana"
indice = 0
while indice < len(palabra):
    print("Índice", indice, "->", palabra[indice])
    indice = indice + 1
# Pregunta: ¿qué ocurre si quitamos la actualización de indice?

# %% [markdown]
# ## 10. Recorrer con for y contar

# %%
palabra = "banana"
for caracter in palabra:
    print(caracter)

contador_a = 0
for caracter in palabra:
    if caracter == "a":
        contador_a = contador_a + 1
print("Número de letras a:", contador_a)
# Punto de ejecución: contar la letra n.

# %% [markdown]
# ## 11. Métodos de transformación
#
# Se invocan con punto y normalmente devuelven una cadena nueva.

# %%
texto = "hola mundo"
print("capitalize:", texto.capitalize())
print("title:", texto.title())
print("upper:", texto.upper())
print("lower:", texto.lower())
print("swapcase:", texto.swapcase())
print("Original:", texto)

# %% [markdown]
# ## 12. Limpiar y sustituir

# %%
entrada = "   Ada Lovelace   "
print("Con espacios: >" + entrada + "<")
print("strip:  >" + entrada.strip() + "<")
print("lstrip: >" + entrada.lstrip() + "<")
print("rstrip: >" + entrada.rstrip() + "<")

frase = "Me gusta Java"
print("Antes:", frase)
print("Después:", frase.replace("Java", "Python"))
# Punto de ejecución: sustituir Java por Kotlin.

# %% [markdown]
# ## 13. Buscar, extremos y relleno
#
# find() devuelve una posición o -1.
# index() produce ValueError si no encuentra.
# startswith() y endswith() devuelven booleanos.
# zfill() rellena con ceros.

# %%
correo = "alumno@iesrafaelalberti.es"
print("find @:", correo.find("@"))
print("find ies:", correo.find("ies"))
print("find xyz:", correo.find("xyz"))
print("index @:", correo.index("@"))
print("count de 'a':", correo.count("a"))
print("Empieza por alumno:", correo.startswith("alumno"))
print("Termina en .es:", correo.endswith(".es"))
print("Termina en .com:", correo.endswith(".com"))
# correo.index("xyz")  # Error intencionado.
print("27 con zfill(6):", "27".zfill(6))

# %% [markdown]
# ## 14. expandtabs(), lstrip() y validación
#
# isalpha(), isdigit() e isspace() devuelven True o False.

# %%
datos = "Nombre\tCurso\tNota"
print("Sin expandtabs:", datos)
print("Con expandtabs:", datos.expandtabs(12))

print("Python es letras:", "Python".isalpha())
print("12345 son dígitos:", "12345".isdigit())
print("Tres espacios son espacios:", "   ".isspace())
print("Python 3 es solo letras:", "Python 3".isalpha())

web = "www.ejemplo.es"
print("lstrip('w.'):", web.lstrip("w."))
# Punto de ejecución: probar Ana María, 123-45, "" y "   ".

# %% [markdown]
# ## 15. partition(), split(), splitlines() y join()
#
# partition() devuelve tres partes.
# split() devuelve una lista, que estudiaremos en la siguiente unidad.
# join() vuelve a unir un iterable de cadenas usando un separador.

# %%
correo = "alumno@iesrafaelalberti.es"
nombres = "Ana,Juan,Lucía"
print("partition:", correo.partition("@"))
print("split:", nombres.split(","))
print("splitlines:", "Primera\nSegunda".splitlines())
palabras = "Python es genial".split()
print("join:", "-".join(palabras))
numeros_como_texto = ["1", "2", "3"]
print("join de números como texto:", ",".join(numeros_como_texto))
# Punto de ejecución: cambiar el separador de join() y observar el resultado.

# %% [markdown]
# ## 16. Analizar una línea paso a paso
#
# Se combinan find() y slicing para extraer un dominio.

# %%
dato = "From stephen.marquard@uct.ac.za Sat Jan 5 09:14:16 2008"
posicion_arroba = dato.find("@")
print("Posición de @:", posicion_arroba)

# %%
posicion_espacio = dato.find(" ", posicion_arroba)
print("Posición del espacio posterior:", posicion_espacio)

# %%
dominio = dato[posicion_arroba + 1:posicion_espacio]
print("Dominio:", dominio)
# Punto de ejecución: cambiar el correo y ejecutar estas tres celdas.

# %% [markdown]
# ## 17. Convertir el análisis en una función

# %%
def extraer_dominio(linea):
    posicion_arroba = linea.find("@")
    if posicion_arroba == -1:
        return ""

    posicion_espacio = linea.find(" ", posicion_arroba)
    if posicion_espacio == -1:
        posicion_espacio = len(linea)

    return linea[posicion_arroba + 1:posicion_espacio]


print(extraer_dominio("From ana@empresa.com mensaje"))
print(extraer_dominio("Línea sin correo"))

# %% [markdown]
# ## 18. Depuración: cadenas vacías
#
# linea[0] falla si linea es una cadena vacía.
# Primero comprobamos la longitud.

# %%
linea = ""
if len(linea) > 0:
    print(linea[0])
else:
    print("Cadena vacía: no se accede a linea[0].")

# %%
def procesar_linea(linea):
    if linea == "":
        print("Línea vacía")
    elif linea.startswith("#"):
        print("Comentario ignorado:", linea)
    else:
        print("Línea procesada:", linea)


procesar_linea("Hola, clase")
procesar_linea("# comentario")
procesar_linea("")

# %% [markdown]
# ## 19. Reto final: ficha de un alumno
#
# Formato válido: ALU-000. Integramos limpieza, validación, slicing,
# recorrido, contador y funciones.

# %%
def contar_vocales(texto):
    contador = 0
    for caracter in texto.lower():
        if caracter in "aeiouáéíóú":
            contador = contador + 1
    return contador


def codigo_valido(codigo):
    codigo = codigo.strip().upper()
    if len(codigo) != 7:
        return False
    if not codigo.startswith("ALU-"):
        return False
    if not codigo[4:].isdigit():
        return False
    return True


nombre_original = "   marta garcía   "
codigo_original = "alu-042"
nombre = nombre_original.strip().title()
codigo = codigo_original.strip().upper()

print("Nombre:", nombre)
print("Código:", codigo)
print("Vocales:", contar_vocales(nombre))
print("¿Código válido?", codigo_valido(codigo_original))

if codigo_valido(codigo_original):
    numero = codigo[4:]
    print("Alumno: {} | Código: {} | Número: {}".format(nombre, codigo, numero))

# Punto de ejecución final: probar ALU-7, DAW-123 y ALU-123.

# %% [markdown]
# ## 20. Actividades para continuar
#
# Resuelve estos ejercicios en nuevas celdas, sin consultar todavía
# expresiones regulares:
#
# 1. Modifica el reto para rechazar espacios interiores y detectar dígitos en el
#    nombre.
# 2. Escribe una función que reciba una línea CSV sencilla, la limpie con
#    split() y devuelva sus campos unidos con ";" mediante join(). Trata una
#    cadena vacía como una entrada sin campos.
# 3. Crea una función que reciba un texto y devuelva cuántas palabras tiene,
#    cuántas líneas contiene y si aparece la palabra "Python" sin distinguir
#    mayúsculas y minúsculas.
# 4. Prueba cada función con una cadena normal, una cadena vacía, espacios,
#    acentos y el separador esperado ausente.
