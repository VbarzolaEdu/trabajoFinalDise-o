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
