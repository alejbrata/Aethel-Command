# agents/agent_models.py

from pydantic import BaseModel
from typing import Optional
import time

# --- MODELO DE AGENTE ---
class Agente(BaseModel):
    """
    Define el estado local de cada agente en el simulador.
    Estas variables modulan el comportamiento y tono de las respuestas generadas por el LLM.
    """
    id: str
    rol: str
    
    # Variables de Comportamiento (0.0 a 100.0)
    tension: float = 20.0       # Estrés actual del agente. Afecta el tono de la respuesta.
    moral: float = 80.0         # Nivel de motivación. Afecta la obediencia y la iniciativa.
    confianza_lider: float = 80.0 # Confianza en el Comandante (jugador).
    
    # Variables Tácticas
    nivel_iniciativa: float = 0.1 # Probabilidad base de desvío (actuar por cuenta propia).
    estado_mision: str = "En espera de órdenes"
    ultima_orden: Optional[str] = None
    
    def actualizar_tension_cruzada(self, tension_externa: float):
        """Implementa la lógica de interacción cruzada."""
        # La tensión recibida de otros agentes (ruido) afecta su propia tensión.
        self.tension += (tension_externa * 0.25) 
        self.tension = min(100.0, self.tension)
        self.moral -= (tension_externa * 0.05)
        self.moral = max(0.0, self.moral)
        
        # En una versión avanzada, aquí se ajustaría la Percepción_Ruido

# --- VARIABLES GLOBALES ---
class EstadoGlobal(BaseModel):
    """
    Define el estado general del escenario. 
    Estas variables influyen en la tensión de todos los agentes.
    """
    caos: float = 20.0          # Nivel global de descontrol (0.0 a 100.0).
    recursos_disponibles: int = 10
    tiempo_inicio: float = time.time()
    tiempo_transcurrido: float = 0.0
    ultima_orden_global: Optional[str] = None

# Inicialización de agentes y estado
ESTADO_GLOBAL_MOTOR = EstadoGlobal()
AGENTES_ACTIVOS = {
    "BRAVO": Agente(id="BRAVO", rol="Bombero Línea de Fuego"),
    "COORDINADOR": Agente(id="COORDINADOR", rol="Base de Mando"),
    "PRENSA": Agente(id="PRENSA", rol="Reportero de Campo", tension=50.0)
}