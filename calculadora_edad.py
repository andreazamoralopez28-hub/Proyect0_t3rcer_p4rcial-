from typing import Literal

TipoMascota = Literal["perro", "gato"]
TamanoPerro = Literal["pequeno", "mediano", "grande"]

FACTORES_PERRO_ADULTO: dict[TamanoPerro, float] = {
    "pequeno": 4.0,
    "mediano": 5.0,
    "grande": 6.5,
}


def edad_a_anios_totales(anios: int, meses: int) -> float:
    """Convierte años y meses en una edad decimal en años."""
    if anios < 0 or meses < 0:
        raise ValueError("La edad y los meses no pueden ser negativos.")
    if meses >= 12:
        raise ValueError("Los meses deben estar entre 0 y 11.")
    return float(anios) + (float(meses) / 12.0) 