"""
Patrón Strategy.
"""

from .entrenamiento_strategy import EntrenamientoStrategy
from .impl.fuerza_strategy import FuerzaStrategy
from .impl.velocidad_strategy import VelocidadStrategy
from .impl.tecnica_strategy import TecnicaStrategy

__all__ = [
    "EntrenamientoStrategy",
    "FuerzaStrategy",
    "VelocidadStrategy",
    "TecnicaStrategy",
]
