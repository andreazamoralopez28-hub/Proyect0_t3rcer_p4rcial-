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


def calcular_edad_humana_gato(edad_anios: float) -> float:
    """Estima la edad humana de un gato a partir de su edad en años."""
    if edad_anios < 0:
        raise ValueError("La edad no puede ser negativa.")
    if edad_anios == 0:
        return 0.0
    if edad_anios <= 1.0:
        return edad_anios * 15.0
    if edad_anios <= 2.0:
        return 15.0 + (edad_anios - 1.0) * 9.0
    return 24.0 + (edad_anios - 2.0) * 4.0


def calcular_edad_humana_perro(
    edad_anios: float,
    tamano: TamanoPerro = "mediano",
) -> float:
    """Estima la edad humana de un perro según su edad en años y tamaño."""
    if edad_anios < 0:
        raise ValueError("La edad no puede ser negativa.")
    if tamano not in FACTORES_PERRO_ADULTO:
        raise ValueError("Tamaño de perro no válido.")
    if edad_anios == 0:
        return 0.0
    if edad_anios <= 1.0:
        return edad_anios * 15.0
    if edad_anios <= 2.0:
        return 15.0 + (edad_anios - 1.0) * 9.0
    return 24.0 + (edad_anios - 2.0) * FACTORES_PERRO_ADULTO[tamano]

def calcular_edad_humana(
    mascota: TipoMascota,
    anios: int,
    meses: int = 0,
    tamano: TamanoPerro = "mediano",
) -> float:
    """Punto de entrada único para calcular la edad humana de perro o gato."""
    edad_total = edad_a_anios_totales(anios, meses)
    if mascota == "gato":
        return calcular_edad_humana_gato(edad_total)
    if mascota == "perro":
        return calcular_edad_humana_perro(edad_total, tamano)
    raise ValueError("Tipo de mascota no soportado.")

def obtener_etapa_vida(edad_humana: float) -> str:
    """Clasifica la etapa de vida aproximada según la edad humana estimada."""
    if edad_humana < 0:
        raise ValueError("La edad humana no puede ser negativa.")
    if edad_humana < 18.0:
        return "Joven / en crecimiento"
    if edad_humana < 45.0:
        return "Adulto joven"
    if edad_humana < 65.0:
        return "Adulto maduro"
    return "Senior / adulto mayor"  