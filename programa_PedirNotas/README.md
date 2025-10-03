# Ejercicio 1 — Funciones que llaman a otras funciones (Python)

Este ejercicio solicita una lista de **notas** (0–10), calcula la **media** y determina la **situación** del alumno ("aprobado", "suspenso" o "matrícula"). Está diseñado para practicar **descomposición en funciones** y **validación de entradas**.

## 📂 Estructura del proyecto

```
.
├── ejercicio1.py        # Código principal del ejercicio
└── README.md            # Este documento
```

> Si usas el fichero tal cual del material, el archivo principal se llama `ejercicio1.py`.

## 🧠 Objetivos de aprendizaje

- Dividir un problema en **funciones pequeñas** y claras.
- Practicar **llamadas encadenadas**: una función invoca a otras.
- Aplicar **validación** de entradas por consola.
- Añadir **type hints** y **docstrings**.

## 🔧 Requisitos

- **Python 3.10+** (recomendado).
- No requiere librerías externas.

## ▶️ Cómo ejecutar

En la carpeta del proyecto, abre una terminal y ejecuta:

```bash
# Windows, macOS o Linux
python ejercicio1.py
```

> En algunos sistemas puede ser `python3` en lugar de `python`.

## 🧩 Diagrama de llamadas (simplificado)

```
main() ─▶ pedir_notas() ─▶ pedir_numero()
        └▶ evaluar_alumno(notas) ─▶ calcular_media(notas)
                                 └▶ situacion(media)
```

## 🗂️ Código principal (resumen)

El programa define y utiliza **4 funciones** clave:

- `pedir_numero(msg, minimo, maximo)`: pide un número y valida el rango.
- `pedir_notas()`: pregunta cuántas notas y solicita cada una.
- `calcular_media(notas)`: obtiene la media aritmética.
- `situacion(media)`: clasifica la media en _matrícula_, _aprobado_ o _suspenso_.
- `evaluar_alumno(notas)`: orquesta el análisis llamando a `calcular_media` y `situacion`.

> El punto de entrada `main()` coordina todo y muestra un **resumen** final.

## 🖥️ Ejemplo de ejecución

```
== Evaluador de notas ==
¿Cuántas notas vas a introducir? 3
Nota 1 (0-10): 7.5
Nota 2 (0-10): 8
Nota 3 (0-10): 6.5

Resumen:
Notas: [7.5, 8.0, 6.5]
Media: 7.33
Situación: aprobado
```

## ✅ Buenas prácticas que ilustra

- **Una sola responsabilidad** por función.
- **Mensajes de error** claros en la validación.
- **Tipado estático** (type hints) para mayor legibilidad.
- **Docstrings** breves y útiles.

## 🧪 Pruebas rápidas (manuales)

- Introduce una nota fuera de rango (p. ej., `-1` o `12`) y verifica que el programa **insiste** hasta recibir un valor válido.
- Prueba con todas las notas ≥ 9 para comprobar que la **situación** sea `matrícula`.

## 🤝 Cómo contribuir

1. Haz un **fork** del repositorio.
2. Crea una rama: `git checkout -b feature/mejora-x`.
3. Haz commit: `git commit -m "Describe la mejora"`.
4. Sube la rama: `git push origin feature/mejora-x`.
5. Abre un **Pull Request**.

## 📜 Licencia

Este ejercicio se publica bajo licencia **MIT** (modifica si usas otra).
