# Práctica 3.0 – Cadenas

## 1. Objetivos

- Manipular cadenas mediante recorridos, índices, rebanadas y métodos.
- Buscar, contar, validar y transformar información.
- Utilizar listas para procesar información textual.
- Reutilizar código y separar responsabilidades mediante funciones.
- Integrar los ejercicios en una aplicación con menú interactivo.

## 2. Código inicial

Se proporciona el archivo `cadenas_practica.py`, que contiene:

- Las constantes necesarias para resolver los ejercicios.
- Las firmas y la documentación de las funciones que debes implementar.
- Las funciones `menu()`, `limpiar()` y `pausa()` ya implementadas.
- La estructura inicial del programa principal.

## 3. Resolución de los ejercicios

Implementa las funciones correspondientes a los 13 ejercicios del enunciado, sustituyendo las instrucciones `pass` por el código necesario.

- Respeta las firmas y conserva la documentación de las funciones proporcionadas.
- Utiliza las constantes definidas cuando corresponda.
- Reutiliza las funciones de ejercicios anteriores para evitar duplicar código.
- Puedes crear funciones auxiliares adicionales para separar responsabilidades.
- Comprueba los resultados utilizando los ejemplos del enunciado y otros valores de entrada.

## 4. Implementación del menú

Completa las funciones `pedir_opcion()`, `procesar_opcion()` y `main()`.

El funcionamiento de la aplicación será el siguiente:

1. Limpiar la consola y mostrar el menú.
2. Solicitar y validar la opción seleccionada.
3. Solicitar los datos necesarios para ejecutar el ejercicio correspondiente.
4. Ejecutar el ejercicio y mostrar los resultados.
5. Realizar una pausa antes de regresar al menú.
6. Repetir el proceso hasta que el usuario seleccione la opción `0`.

Utiliza las funciones `menu()`, `limpiar()` y `pausa()` proporcionadas.

## 5. Gestión de excepciones

Implementa el lanzamiento de las excepciones indicadas en el apartado `Raises` de los docstrings.

Las funciones de los ejercicios deben detectar los argumentos incorrectos y lanzar las excepciones correspondientes, incluyendo un mensaje descriptivo en castellano.

Las excepciones lanzadas durante la ejecución de los ejercicios deberán propagarse hasta `main()`, donde serán capturadas y gestionadas sin finalizar la aplicación.

La función `pedir_opcion()` gestionará sus propias excepciones durante la validación de la entrada.

Comprueba que, después de producirse un error, el programa muestra el mensaje correspondiente y permite continuar utilizando el menú.

## 6. Requisitos de programación

- Utiliza anotaciones de tipos en las funciones y en la definición inicial de las variables.
- Documenta las nuevas funciones mediante docstrings.
- Separa las responsabilidades de las funciones.
- Valida las entradas del usuario y gestiona adecuadamente las excepciones.
- No utilices `while True`.
- Utiliza bucles para recorrer las cadenas cuando corresponda.
- No utilices `split()` excepto en el ejercicio 3.0.10.
- No utilices `count()` para resolver los ejercicios de conteo.
- En el ejercicio 3.0.1, realiza el recorrido inverso mediante un bucle y el acceso a los caracteres por su índice, sin utilizar `reversed()` ni rebanadas.
- En los ejercicios 3.0.3 y 3.0.11, utiliza índices y rebanadas para extraer las subcadenas.
- En el ejercicio 3.0.8, utiliza un bucle y el método `find()`.
- En el ejercicio 3.0.10, incluye el comentario solicitado sobre las ventajas de utilizar listas y cadenas.

## 7. Estructura

![Estructura de llamadas de la aplicación](./assets/diagrama.png)

## 8. Entrega

Desarrolla la práctica en el repositorio de GitHub proporcionado.

Una vez completados y comprobados todos los ejercicios, entrega la tarea en Moodle indicando **Finalizado**.

---

[Enlace al enunciado de los ejercicios](https://revilofe.github.io/section1/u03/practica/PROG-U3.-Practica000/)
