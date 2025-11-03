"""
Servicio de gestión de entrenamientos
Orquesta la lógica de negocio relacionada con entrenamientos.
"""

from typing import List
from ..entidades.jugador import Jugador
from ..patrones.strategy.entrenamiento_strategy import EntrenamientoStrategy


class EntrenamientoService:
    """
    Servicio para gestionar entrenamientos aplicando el patrón Strategy.
    """

    def __init__(self) -> None:
        """Inicializa el servicio de entrenamientos."""
        self._estrategia: EntrenamientoStrategy | None = None

    def establecer_estrategia(self, estrategia: EntrenamientoStrategy) -> None:
        """
        Establece la estrategia de entrenamiento a utilizar.
        
        Args:
            estrategia: Estrategia de entrenamiento
        """
        self._estrategia = estrategia

    def entrenar_jugador(self, jugador: Jugador) -> None:
        """
        Entrena a un jugador con la estrategia establecida.
        
        Args:
            jugador: Jugador a entrenar
            
        Raises:
            ValueError: Si no se ha establecido una estrategia
        """
        if not self._estrategia:
            raise ValueError("No se ha establecido una estrategia de entrenamiento")
        
        if jugador.lesionado:
            print(f"⚠️  {jugador.nombre} está lesionado y no puede entrenar")
            return
        
        self._estrategia.entrenar(jugador)

    def entrenar_equipo(self, jugadores: List[Jugador]) -> None:
        """
        Entrena a un grupo de jugadores con la estrategia establecida.
        
        Args:
            jugadores: Lista de jugadores a entrenar
            
        Raises:
            ValueError: Si no se ha establecido una estrategia
        """
        if not self._estrategia:
            raise ValueError("No se ha establecido una estrategia de entrenamiento")
        
        print(f"\n📋 Iniciando sesión de entrenamiento: {self._estrategia.descripcion()}")
        print(f"   Jugadores: {len(jugadores)}")
        print("-" * 60)
        
        entrenados = 0
        lesionados = 0
        
        for jugador in jugadores:
            if jugador.lesionado:
                lesionados += 1
                print(f"⚠️  {jugador.nombre} está lesionado - NO ENTRENA")
            else:
                self._estrategia.entrenar(jugador)
                entrenados += 1
        
        print("-" * 60)
        print(f"✅ Entrenamiento completado: {entrenados} jugadores entrenados, {lesionados} lesionados\n")

    def entrenar_con_estrategia(
        self,
        jugador: Jugador,
        estrategia: EntrenamientoStrategy
    ) -> None:
        """
        Entrena a un jugador con una estrategia específica sin cambiar la estrategia actual.
        
        Args:
            jugador: Jugador a entrenar
            estrategia: Estrategia a aplicar
        """
        if jugador.lesionado:
            print(f"⚠️  {jugador.nombre} está lesionado y no puede entrenar")
            return
        
        estrategia.entrenar(jugador)
