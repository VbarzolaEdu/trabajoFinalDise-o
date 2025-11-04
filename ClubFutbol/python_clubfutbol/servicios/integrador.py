"""
Integrador generado automáticamente - /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/servicios
Fecha: 2025-11-04 17:19:11
Archivos integrados: 3
"""

# === __init__.py ===
"""
Módulo de servicios de negocio.
"""

from .jugador_service import JugadorService
from .entrenamiento_service import EntrenamientoService

__all__ = [
    "JugadorService",
    "EntrenamientoService",
]


# === entrenamiento_service.py ===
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


# === jugador_service.py ===
"""
Servicio de gestión de jugadores
Orquesta la lógica de negocio relacionada con jugadores.
"""

from typing import List, Optional
from ..entidades.jugador import Jugador
from ..entidades.equipo import Equipo
from ..entidades.lesion import Lesion
from ..patrones.factory.jugador_factory import JugadorFactory
from ..patrones.observer.observer import Observer


class JugadorService:
    """
    Servicio para gestionar operaciones relacionadas con jugadores.
    """

    def __init__(self) -> None:
        """Inicializa el servicio de jugadores."""
        self._factory = JugadorFactory()

    def crear_jugador(self, tipo: str, nombre: str, edad: int) -> Jugador:
        """
        Crea un jugador usando el factory.
        
        Args:
            tipo: Tipo de jugador
            nombre: Nombre del jugador
            edad: Edad del jugador
            
        Returns:
            Jugador creado
        """
        return self._factory.crear_jugador(tipo, nombre, edad)

    def registrar_jugador_en_equipo(
        self,
        jugador: Jugador,
        equipo: Equipo,
        observador: Optional[Observer] = None
    ) -> None:
        """
        Registra un jugador en un equipo y opcionalmente le asigna un observador.
        
        Args:
            jugador: Jugador a registrar
            equipo: Equipo donde se registra
            observador: Observador opcional (médico)
        """
        equipo.agregar_jugador(jugador)
        if observador:
            jugador.agregar_observador(observador)

    def registrar_lesion(
        self,
        jugador: Jugador,
        tipo_lesion: str,
        dias_recuperacion: int,
        descripcion: str = ""
    ) -> Lesion:
        """
        Registra una lesión de un jugador.
        
        Args:
            jugador: Jugador lesionado
            tipo_lesion: Tipo de lesión
            dias_recuperacion: Días de recuperación
            descripcion: Descripción adicional
            
        Returns:
            Objeto Lesion creado
        """
        lesion = Lesion(jugador, tipo_lesion, dias_recuperacion, descripcion)
        jugador.lesionar(tipo_lesion, dias_recuperacion)
        return lesion

    def recuperar_jugador(self, jugador: Jugador) -> None:
        """
        Marca a un jugador como recuperado.
        
        Args:
            jugador: Jugador a recuperar
        """
        jugador.recuperar()

    def listar_jugadores_por_posicion(
        self,
        jugadores: List[Jugador],
        posicion: str
    ) -> List[Jugador]:
        """
        Filtra jugadores por posición.
        
        Args:
            jugadores: Lista de jugadores
            posicion: Posición a filtrar
            
        Returns:
            Lista de jugadores de la posición especificada
        """
        return [j for j in jugadores if j.posicion.lower() == posicion.lower()]

    def obtener_estadisticas_jugador(self, jugador: Jugador) -> dict:
        """
        Obtiene las estadísticas de un jugador.
        
        Args:
            jugador: Jugador del cual obtener estadísticas
            
        Returns:
            Diccionario con las estadísticas
        """
        return {
            "nombre": jugador.nombre,
            "edad": jugador.edad,
            "posicion": jugador.posicion,
            "velocidad": jugador.velocidad,
            "fuerza": jugador.fuerza,
            "tecnica": jugador.tecnica,
            "lesionado": jugador.lesionado,
            "promedio": (jugador.velocidad + jugador.fuerza + jugador.tecnica) / 3
        }


