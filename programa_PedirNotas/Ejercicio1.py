from typing import List


def pedir_numero(msg: str, minimo: float, maximo: float) -> float:
    """Pide un número al usuario y valida que esté entre [minimo, maximo]."""
    while True:
        try:
            valor = float(input(msg))
            if minimo <= valor <= maximo:
                return valor
            print(f"⚠️ Debe estar entre {minimo} y {maximo}.")
        except ValueError:
            print("⚠️ Introduce un número válido (usa punto decimal si es necesario).")


def pedir_notas() -> List[float]:
    """Solicita cuántas notas se van a introducir y luego cada nota (0–10)."""
    n = int(pedir_numero("¿Cuántas notas vas a introducir? ", 1, 100))
    notas: List[float] = []
    for i in range(1, n + 1):
        nota = pedir_numero(f"Nota {i} (0-10): ", 0.0, 10.0)
        notas.append(nota)
    return notas


def calcular_media(notas: List[float]) -> float:
    """Devuelve la media aritmética de la lista de notas (asume lista no vacía)."""
    return sum(notas) / len(notas)


def situacion(media: float) -> str:
    """Clasifica al alumno según la media."""
    if media >= 9.0:
        return "matrícula"
    elif media >= 5.0:
        return "aprobado"
    else:
        return "suspenso"


def evaluar_alumno(notas: List[float]) -> tuple[float, str]:
    """Orquesta el análisis: calcula la media y decide la situación.
    Llama a `calcular_media` y luego a `situacion`.
    """
    media = calcular_media(notas)
    estado = situacion(media)
    return media, estado


def main() -> None:
    print("== Evaluador de notas ==")
    notas = pedir_notas()               # ▶ llama a pedir_numero() internamente
    media, estado = evaluar_alumno(notas)  # ▶ llama a calcular_media() y situacion()

    print("\nResumen:")
    print(f"Notas: {notas}")
    print(f"Media: {media:.2f}")
    print(f"Situación: {estado}")


if __name__ == "__main__":
    main()