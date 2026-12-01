
"""Práctica 3.0 - Cadenas.

Módulo: Programación (0485)
Unidad 3: Colecciones y estructuras de datos.
"""


VOCALES: str = "aeiouáéíóú"
PREFIJO_CODIGO: str = "ALU-"
LONGITUD_CODIGO: int = 7
OPCION_SALIR: int = 0
OPCION_MAXIMA: int = 13


# ============================================================
# EJERCICIOS
# ============================================================


# Ejercicio 3.0.1
def recorrer_hacia_atras(texto: str) -> None:
    """Muestra los caracteres de una cadena en orden inverso.

    Cada carácter se muestra en una línea independiente,
    comenzando por el último y terminando por el primero.

    Args:
        texto: Cadena que se desea recorrer.

    Example:
        recorrer_hacia_atras("Python")

        n
        o
        h
        t
        y
        P
    """
    pass


# Ejercicio 3.0.2
def mostrar_rebanadas(fruta: str) -> None:
    """Muestra diferentes rebanadas de una cadena.

    Muestra, en este orden:
        - La cadena completa.
        - Los caracteres de la segunda a la cuarta posición.
        - Los tres últimos caracteres.
        - Los caracteres alternos empezando por el primero.
        - La cadena invertida.

    Args:
        fruta: Cadena sobre la que se realizan las operaciones.

    Example:
        mostrar_rebanadas("banana")

        banana
        ana
        ana
        bnn
        ananab
    """
    pass


# Ejercicio 3.0.3
def formatear_codigo(codigo: str) -> str:
    """Extrae y formatea los componentes de un código.

    El código contiene el centro, el ciclo y el año,
    separados mediante dos guiones.

    Ninguno de los tres componentes puede estar vacío.
    No se permite utilizar el método split().

    Args:
        codigo: Código con formato CENTRO-CICLO-AÑO.

    Returns:
        Cadena con el centro, el ciclo y el año formateados.

    Raises:
        ValueError: Si el código no contiene exactamente
            dos guiones o alguno de sus componentes está vacío.

    Example:
        >>> formatear_codigo("IES-DAW-2026")
        'Centro: IES | Ciclo: DAW | Año: 2026'
    """
    pass


# Ejercicio 3.0.4
def normalizar_nombre(nombre: str) -> str:
    """Normaliza el formato de un nombre.

    Elimina los espacios exteriores y capitaliza cada palabra.

    Args:
        nombre: Nombre original.

    Returns:
        Nombre normalizado.

    Example:
        >>> normalizar_nombre("  ana garcía  ")
        'Ana García'
    """
    pass


# Ejercicio 3.0.5
def cuenta(texto: str, letra: str) -> int:
    """Cuenta las apariciones de un carácter en una cadena.

    La búsqueda distingue entre mayúsculas y minúsculas.
    No se permite utilizar el método count().

    Args:
        texto: Cadena en la que se realiza la búsqueda.
        letra: Carácter que se desea contar.

    Returns:
        Número de apariciones del carácter.

    Raises:
        ValueError: Si letra no contiene exactamente
            un carácter.

    Example:
        >>> cuenta("consuelo", "o")
        2
    """
    pass


# Ejercicio 3.0.6
def mostrar_conteo_vocales(frase: str) -> None:
    def contador():
        print("Hola causas")

    """Muestra el número de apariciones de cada vocal.

    No distingue entre mayúsculas y minúsculas.
    Las vocales acentuadas se contabilizan por separado.

    Args:
        frase: Cadena en la que se cuentan las vocales.

    Example:
        mostrar_conteo_vocales("Árbol y avión")

        a: 1
        e: 0
        i: 1
        o: 1
        u: 0
        á: 1
        é: 0
        í: 0
        ó: 1
        ú: 0
    """
    pass


# Ejercicio 3.0.7
def comprobar_extremos(frase: str, palabra: str) -> None:
    """Comprueba la presencia y posición de una subcadena.

    No distingue entre mayúsculas y minúsculas e ignora
    los espacios exteriores de ambas cadenas.

    Args:
        frase: Cadena en la que se realiza la búsqueda.
        palabra: Subcadena que se desea buscar.

    Raises:
        ValueError: Si la palabra buscada está vacía
            o contiene únicamente espacios.

    Example:
        comprobar_extremos("Python facilita aprender", "python")

        Contiene: True
        Empieza por ella: True
        Termina por ella: False
    """
    pass


# Ejercicio 3.0.8
def cuenta_apariciones(texto: str, buscada: str) -> int:
    """Cuenta las apariciones no solapadas de una subcadena.

    Si la cadena buscada está vacía o no aparece en el texto,
    devuelve cero.

    Args:
        texto: Cadena en la que se realiza la búsqueda.
        buscada: Subcadena que se desea contar.

    Returns:
        Número de apariciones no solapadas.

    Example:
        >>> cuenta_apariciones("aaa", "aa")
        1
    """
    pass


# Ejercicio 3.0.9
def codigo_valido(codigo: str) -> bool:
    """Comprueba si un código de alumno es válido.

    El formato correcto es ALU-000, donde los tres últimos
    caracteres deben ser dígitos.

    Se admiten espacios exteriores y diferencias entre
    mayúsculas y minúsculas.

    Args:
        codigo: Código que se desea validar.

    Returns:
        True si el código es válido; False en caso contrario.

    Example:
        >>> codigo_valido("alu-042")
        True
        >>> codigo_valido("ALU-12")
        False
    """
    pass


# Ejercicio 3.0.10
def mostrar_nombres(entrada: str) -> None:
    """Procesa y muestra una cadena de nombres.

    Los nombres están separados por comas. Se deben ignorar
    los elementos vacíos y normalizar los nombres.

    Durante el procesamiento se utilizará una lista.

    Los nombres se mostrarán primero uno por línea y después
    todos juntos en una única línea, separados por comas
    y espacios.

    Args:
        entrada: Cadena con nombres separados por comas.

    Example:
        mostrar_nombres(" Ana, juan, , Lucía ")

        Ana
        Juan
        Lucía
        Ana, Juan, Lucía
    """
    pass


# Ejercicio 3.0.11
def extraer_dominio(linea: str) -> str:
    """Extrae el dominio de un correo electrónico.

    Si la línea no contiene el carácter @, devuelve una
    cadena vacía.

    Si no existe un separador después del dominio, se
    considera que este llega hasta el final de la línea.

    Args:
        linea: Cadena que contiene un correo electrónico.

    Returns:
        Dominio encontrado o una cadena vacía.

    Example:
        >>> extraer_dominio("From ana@empresa.com mensaje recibido")
        'empresa.com'
    """
    pass


# Ejercicio 3.0.12
def procesar_linea(linea: str) -> str:
    """Clasifica y procesa una línea de texto.

    Una línea vacía o formada únicamente por espacios
    se considera una línea vacía.

    Una línea que comienza por #, después de eliminar
    los espacios exteriores, se considera un comentario.

    Cualquier otra línea se considera una línea procesable.

    Args:
        linea: Cadena que se desea procesar.

    Returns:
        Mensaje con el resultado del procesamiento.

    Example:
        >>> procesar_linea("   ")
        'Línea vacía'
        >>> procesar_linea("# comentario")
        'Comentario ignorado: # comentario'
        >>> procesar_linea("Hola")
        'Línea procesada: Hola'
    """
    pass


# Ejercicio 3.0.13
def contar_vocales(texto: str) -> int:
    """Cuenta el número total de vocales de una cadena.

    Incluye las vocales acentuadas y no distingue entre
    mayúsculas y minúsculas.

    Args:
        texto: Cadena en la que se cuentan las vocales.

    Returns:
        Número total de vocales.

    Example:
        >>> contar_vocales("Marta García")
        5
    """
    pass


def mostrar_ficha(
    nombre_original: str,
    codigo_original: str
) -> None:
    """Muestra la ficha de un alumno si su código es válido.

    La ficha debe incluir:
        - Nombre normalizado.
        - Código en mayúsculas y sin espacios exteriores.
        - Número del alumno, conservando los ceros iniciales.
        - Número total de vocales del nombre.

    Si el código no es válido, muestra un mensaje de error
    y no muestra la ficha.

    Args:
        nombre_original: Nombre original del alumno.
        codigo_original: Código original del alumno.

    Example:
        mostrar_ficha("  marta garcía  ", "alu-042")

        Nombre: Marta García
        Código: ALU-042
        Número: 042
        Vocales: 5
    """
    pass


# ============================================================
# FUNCIONES AUXILIARES
# ============================================================


def limpiar(lineas: int = 30) -> None:
    """Desplaza el contenido visible de la consola.

    Args:
        lineas: Número de líneas en blanco que se muestran.
    """
    for _ in range(lineas):
        print()


def pausa() -> None:
    """Detiene temporalmente la ejecución del programa."""
    input("\nPulsa ENTER para continuar...")


# ============================================================
# GESTIÓN DEL MENÚ
# ============================================================


def menu() -> None:
    """Muestra las opciones disponibles del menú principal."""
    print("=" * 50)
    print("           PRÁCTICA 3.0 - CADENAS")
    print("=" * 50)
    print(" 1. Recorrido hacia atrás")
    print(" 2. Índices y rebanadas")
    print(" 3. Extraer un código")
    print(" 4. Normalizar un nombre")
    print(" 5. Contar un carácter")
    print(" 6. Contar vocales individualmente")
    print(" 7. Buscar y comprobar extremos")
    print(" 8. Contar apariciones no solapadas")
    print(" 9. Validar un código de alumno")
    print("10. Separar y volver a unir nombres")
    print("11. Extraer un dominio")
    print("12. Procesar líneas seguras")
    print("13. Mostrar ficha de un alumno")
    print("-" * 50)
    print(" 0. Salir")
    print("=" * 50)


def pedir_opcion() -> int:
    """Solicita y valida una opción del menú.

    Solicita repetidamente una opción hasta que el usuario
    introduzca un número entero dentro del rango permitido.

    Captura las excepciones ValueError producidas durante
    la conversión de la entrada a un número entero.

    Si la opción no es válida, informa al usuario y vuelve
    a solicitarla.

    Returns:
        Opción válida seleccionada por el usuario.
    """
    pass


def procesar_opcion(opcion: int) -> None:
    """Ejecuta el ejercicio correspondiente a una opción.

    Solicita los datos necesarios para el ejercicio,
    llama a las funciones correspondientes y muestra
    los resultados cuando sea necesario.

    No captura las excepciones lanzadas por las funciones
    de los ejercicios, permitiendo su propagación.

    Args:
        opcion: Número del ejercicio seleccionado.

    Raises:
        ValueError: Si alguna de las funciones ejecutadas
            detecta un valor incorrecto en sus argumentos.
    """
    pass


# ============================================================
# PROGRAMA PRINCIPAL
# ============================================================


def main() -> None:
    """Controla el flujo principal del programa.

    Limpia la consola, muestra el menú, solicita una opción
    y ejecuta el ejercicio seleccionado.

    Captura las excepciones ValueError producidas durante
    la ejecución de los ejercicios y muestra su mensaje
    sin finalizar la aplicación.

    Después de cada ejercicio, incluso si se produce un
    error, realiza una pausa antes de regresar al menú.

    El programa finaliza cuando se selecciona la opción
    correspondiente a salir.
    """
    pass


if __name__ == "__main__":
    main()
