"""
Implementaciones concretas de estrategias de entrenamiento.
"""

from .fuerza_strategy import FuerzaStrategy
from .velocidad_strategy import VelocidadStrategy
from .tecnica_strategy import TecnicaStrategy

__all__ = [
    "FuerzaStrategy",
    "VelocidadStrategy",
    "TecnicaStrategy",
]
