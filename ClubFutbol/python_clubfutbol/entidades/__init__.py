"""
Módulo de entidades del dominio.
"""

from .jugador import Jugador, Delantero, Defensor, Mediocampista, Arquero
from .equipo import Equipo
from .lesion import Lesion

__all__ = [
    "Jugador",
    "Delantero",
    "Defensor",
    "Mediocampista",
    "Arquero",
    "Equipo",
    "Lesion",
]
