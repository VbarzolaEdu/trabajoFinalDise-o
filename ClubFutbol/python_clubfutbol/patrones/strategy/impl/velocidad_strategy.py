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
