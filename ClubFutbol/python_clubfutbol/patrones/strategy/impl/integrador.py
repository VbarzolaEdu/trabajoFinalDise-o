"""
Integrador generado automáticamente - /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones/strategy/impl
Fecha: 2025-11-04 17:19:11
Archivos integrados: 4
"""

# === __init__.py ===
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


# === fuerza_strategy.py ===
"""
Estrategia concreta: Entrenamiento de Fuerza
"""

from typing import TYPE_CHECKING
from ..entrenamiento_strategy import EntrenamientoStrategy

if TYPE_CHECKING:
    from ....entidades.jugador import Jugador


class FuerzaStrategy(EntrenamientoStrategy):
    """
    Estrategia de entrenamiento enfocada en mejorar la fuerza.
    """

    def entrenar(self, jugador: 'Jugador') -> None:
        """
        Aplica entrenamiento de fuerza al jugador.
        
        Args:
            jugador: Jugador a entrenar
        """
        print(f"💪 Entrenamiento de FUERZA para {jugador.nombre}")
        jugador.fuerza += 5
        jugador.velocidad -= 1  # Pequeña pérdida de velocidad
        print(f"   Fuerza: +5 → {jugador.fuerza}")
        print(f"   Velocidad: -1 → {jugador.velocidad}")

    def descripcion(self) -> str:
        """
        Descripción de la estrategia.
        
        Returns:
            Descripción de la estrategia
        """
        return "Entrenamiento de Fuerza: +5 Fuerza, -1 Velocidad"


# === tecnica_strategy.py ===
"""
Estrategia concreta: Entrenamiento de Técnica
"""

from typing import TYPE_CHECKING
from ..entrenamiento_strategy import EntrenamientoStrategy

if TYPE_CHECKING:
    from ....entidades.jugador import Jugador


class TecnicaStrategy(EntrenamientoStrategy):
    """
    Estrategia de entrenamiento enfocada en mejorar la técnica.
    """

    def entrenar(self, jugador: 'Jugador') -> None:
        """
        Aplica entrenamiento de técnica al jugador.
        
        Args:
            jugador: Jugador a entrenar
        """
        print(f"⚽ Entrenamiento de TÉCNICA para {jugador.nombre}")
        jugador.tecnica += 5
        print(f"   Técnica: +5 → {jugador.tecnica}")

    def descripcion(self) -> str:
        """
        Descripción de la estrategia.
        
        Returns:
            Descripción de la estrategia
        """
        return "Entrenamiento de Técnica: +5 Técnica"


# === velocidad_strategy.py ===
"""
Estrategia concreta: Entrenamiento de Velocidad
"""

from typing import TYPE_CHECKING
from ..entrenamiento_strategy import EntrenamientoStrategy

if TYPE_CHECKING:
    from ....entidades.jugador import Jugador


class VelocidadStrategy(EntrenamientoStrategy):
    """
    Estrategia de entrenamiento enfocada en mejorar la velocidad.
    """

    def entrenar(self, jugador: 'Jugador') -> None:
        """
        Aplica entrenamiento de velocidad al jugador.
        
        Args:
            jugador: Jugador a entrenar
        """
        print(f"⚡ Entrenamiento de VELOCIDAD para {jugador.nombre}")
        jugador.velocidad += 5
        jugador.fuerza -= 1  # Pequeña pérdida de fuerza
        print(f"   Velocidad: +5 → {jugador.velocidad}")
        print(f"   Fuerza: -1 → {jugador.fuerza}")

    def descripcion(self) -> str:
        """
        Descripción de la estrategia.
        
        Returns:
            Descripción de la estrategia
        """
        return "Entrenamiento de Velocidad: +5 Velocidad, -1 Fuerza"


