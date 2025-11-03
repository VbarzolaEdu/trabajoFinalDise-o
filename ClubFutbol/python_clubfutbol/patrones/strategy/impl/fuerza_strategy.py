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
