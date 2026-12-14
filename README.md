
<p align="center">
  <img src="imagenes/Logotipo%20UIDE%20con%20escudo%20dorado.png" width="300">
</p>

<h1 align="center">ADIVINA EL NÚMERO</h1>

<h3 align="center">
Proyecto Integrador - Lógica de Programación
</h3>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Visual%20Studio%20Code-007ACC">
  <img src="https://img.shields.io/badge/GitHub-181717?logo=github">
  <img src="https://img.shields.io/badge/PSeInt-Algoritmos-green">
</p>

---

## Información general

| Información | Descripción |
|---|---|
| Universidad | Universidad Internacional del Ecuador |
| Estudiante | Kevin Martin Chávez Pancho |
| Carrera | Ingeniería en Ciberseguridad |
| Asignatura | Lógica de Programación |
| Docente | Heredia Jiménez Estefanía Vanessa |
| Nivel | Primer Nivel |
| Fecha | 13/12/2026 |

---

## Introducción

Las nuevas tecnologías desempeñan un papel fundamental
en la sociedad, facilitando el aprendizaje, la innovación
y la resolución de problemas.

El presente proyecto integrador permite aplicar los
conocimientos adquiridos durante las cuatro unidades
de la asignatura de Lógica de Programación mediante
el desarrollo de un sistema interactivo en Python.

## Descripción del proyecto

El sistema "Adivina el número" consiste en generar
un número aleatorio entre 1 y 100, el cual deberá
ser adivinado por el usuario mediante diferentes
intentos y pistas proporcionadas por el programa.

## Objetivo del proyecto

Desarrollar una solución informática funcional mediante
Python, aplicando estructuras condicionales, repetitivas,
funciones, librerías propias, programación modular,
validación de datos y control de errores.

---

## Funcionalidades del sistema

- Generación de números aleatorios.
- Ingreso y validación de números.
- Comparación de valores.
- Presentación de pistas.
- Conteo de intentos válidos.
- Manejo de excepciones.
- Presentación de resultados.
- Reinicio de partidas.
- Finalización del programa.
- Implementación de funciones y librerías propias.

---

## Tecnologías utilizadas

| Tecnología | Utilización |
|---|---|
| Python | Lenguaje de programación |
| Visual Studio Code | Entorno de desarrollo |
| Google Colab | Desarrollo inicial |
| PSeInt | Pseudocódigo y diagramas |
| GitHub | Control de versiones |
| Diagrams.net | Diseño de diagramas |
| Canva | Presentación del proyecto |

---

## Cronograma de actividades

| Semana | Actividad |
|---|---|
| 1 | Investigación y análisis del problema |
| 2 | Selección y definición del sistema |
| 3 | Diseño de diagramas funcionales |
| 4 | Diseño de arquitectura y pseudocódigo |
| 5 | Configuración del entorno y GitHub |
| 6 | Desarrollo inicial en Python |
| 7 | Implementación de funciones y validaciones |
| 8 | Pruebas, documentación y presentación |

---

## Diagrama de flujo

Representación gráfica de los procesos,
decisiones, validaciones y estructuras repetitivas
implementadas en el sistema.

<p align="center">
  <img src="imagenes/Diagrama%20de%20flujo.png" width="600">
</p>

<p align="center">
  Figura 1. Diagrama de flujo del sistema.
</p>

---

## Diagrama de usuario

Representación de la interacción del usuario
con las funcionalidades del sistema.

<p align="center">
  <img src="imagenes/Diagrama%20de%20usuario.png" width="750">
</p>

<p align="center">
  Figura 2. Diagrama de usuario.
</p>

---

## Arquitectura del software

El sistema utiliza una arquitectura monolítica modular,
separando el programa principal de las funciones
reutilizables mediante una librería propia.

    Usuario
       |
       v
    main.py
       |
       v
    librerias/funciones.py
       |
       v
    Librería random

---

## Estructura del proyecto

    AdivinaElNumero/
    |
    |-- librerias/
    |   |-- __init__.py
    |   |-- funciones.py
    |
    |-- imagenes/
    |   |-- Diagrama de flujo.png
    |   |-- Diagrama de usuario.png
    |   |-- Logotipo UIDE con escudo dorado.png
    |
    |-- main.py
    |-- README.md

---

## Funciones implementadas

| Función | Descripción |
|---|---|
| mostrarEncabezado() | Presenta el encabezado del juego |
| generarNumero() | Genera el número aleatorio |
| ingresarNumero() | Solicita y valida los datos |
| compararNumeros() | Compara los números |
| mostrarResultados() | Presenta los resultados |
| continuarJuego() | Controla las nuevas partidas |

---

## Validaciones y control de errores

El sistema utiliza estructuras condicionales y
manejo de excepciones mediante try y except.

Las principales validaciones son:

- Ingreso exclusivo de números enteros.
- Validación del rango entre 1 y 100.
- Control del ingreso de letras y decimales.
- Validación de las opciones S y N.
- Conteo únicamente de intentos válidos.

---

## Instalación y ejecución

### Requisitos

- Python 3.
- Visual Studio Code.
- Extensión Python de Microsoft.

### Ejecutar el sistema

Abrir la carpeta del proyecto en Visual Studio Code
y ejecutar el siguiente comando:

    python main.py

No es necesario instalar librerías adicionales,
debido a que se utiliza la librería estándar random
de Python.

---

## Presentación del proyecto

La presentación contiene la explicación de la
problemática, planificación, diseño, arquitectura,
desarrollo e impacto tecnológico del sistema.

<!-- COLOCAR AQUI EL ENLACE DEL IFRAME DE CANVA -->

<p align="center">
  <div style="position: relative; width: 100%; height: 0; padding-top: 56.2500%;
 padding-bottom: 0; box-shadow: 0 2px 8px 0 rgba(63,69,81,0.16); margin-top: 1.6em; margin-bottom: 0.9em; overflow: hidden;
 border-radius: 8px; will-change: transform;">
  <iframe loading="lazy" style="position: absolute; width: 100%; height: 100%; top: 0; left: 0; border: none; padding: 0;margin: 0;"
    src="https://www.canva.com/design/DAHdrHWVZxA/x3LyG3LimFn6qdCp7Z0pGg/view?embed" allowfullscreen="allowfullscreen" allow="fullscreen">
  </iframe>
</div>
<a href="https:&#x2F;&#x2F;www.canva.com&#x2F;design&#x2F;DAHdrHWVZxA&#x2F;x3LyG3LimFn6qdCp7Z0pGg&#x2F;view?utm_content=DAHdrHWVZxA&amp;utm_campaign=designshare&amp;utm_medium=embeds&amp;utm_source=link" target="_blank" rel="noopener">Logica de Programacion</a> de kevinpm_2002
</div>
<a href="https:&#x2F;&#x2F;www.canva.com&#x2F;design&#x2F;DAHdrHWVZxA&#x2F;x3LyG3LimFn6qdCp7Z0pGg&#x2F;view?utm_content=DAHdrHWVZxA&amp;utm_campaign=designshare&amp;utm_medium=embeds&amp;utm_source=link" target="_blank" rel="noopener">Logica de Programacion</a> de kevinpm_2002">
    <img src="https://img.shields.io/badge/VER_PRESENTACIÓN-CANVA-00C4CC?style=for-the-badge&logo=canva&logoColor=white">
  </a>
</p>

<p align="center">
  Haz clic en el botón para visualizar la presentación.
</p>

---

## Impacto de las nuevas tecnologías en la sociedad

El desarrollo de soluciones informáticas permite
fortalecer el aprendizaje, el pensamiento lógico
y la resolución de problemas.

El sistema desarrollado representa un ejemplo de
cómo la programación puede contribuir a la educación
mediante herramientas interactivas y retroalimentación
inmediata.

## Proyección futura

- Implementación de una interfaz gráfica.
- Incorporación de niveles de dificultad.
- Sistema de puntuaciones.
- Registro de jugadores.
- Almacenamiento en bases de datos.
- Desarrollo de una versión web o móvil.

---

## Conclusión

El desarrollo del proyecto integrador permitió aplicar
los conocimientos adquiridos durante la asignatura
de Lógica de Programación.

Mediante funciones, librerías, condicionales, bucles
y validaciones se desarrolló un sistema funcional,
organizado y modular.

El proyecto demuestra la importancia de la tecnología
como herramienta para el aprendizaje, la innovación
y la resolución de problemas en la sociedad.

---

## Autor

**Kevin Martin Chávez Pancho**

Ingeniería en Ciberseguridad

Universidad Internacional del Ecuador

---

<p align="center">
  <b>Universidad Internacional del Ecuador</b>
</p>

<p align="center">
  Proyecto Integrador | Lógica de Programación | 2026
</p>
