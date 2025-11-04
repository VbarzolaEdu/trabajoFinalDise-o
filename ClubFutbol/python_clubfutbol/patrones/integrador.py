"""
Integrador generado automáticamente - /home/valentin/escritorio/diseñoDeSistemas/trabajoFinalDiseño/ClubFutbol/python_clubfutbol/patrones
Fecha: 2025-11-04 17:19:11
Archivos integrados: 1
"""

# === __init__.py ===
"""
Módulo de patrones de diseño.
"""

from .singleton.club_singleton import ClubSingleton
from .factory.jugador_factory import JugadorFactory
from .observer.observer import Observer, MedicoObserver
from .observer.observable import Observable
from .strategy.entrenamiento_strategy import EntrenamientoStrategy
from .strategy.impl.fuerza_strategy import FuerzaStrategy
from .strategy.impl.velocidad_strategy import VelocidadStrategy
from .strategy.impl.tecnica_strategy import TecnicaStrategy

__all__ = [
    "ClubSingleton",
    "JugadorFactory",
    "Observer",
    "MedicoObserver",
    "Observable",
    "EntrenamientoStrategy",
    "FuerzaStrategy",
    "VelocidadStrategy",
    "TecnicaStrategy",
]


