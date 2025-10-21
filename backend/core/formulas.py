# backend/core/formulas.py

from agents.agent_models import Agente, ESTADO_GLOBAL_MOTOR, AGENTES_ACTIVOS
from typing import Dict

def calcular_claridad_orden(comando: str) -> float:
    """
    Simula el análisis de la claridad y ambigüedad de la orden.
    En el TFM final, esto lo hará un análisis NLP más sofisticado.
    """
    if len(comando) < 5 or any(word in comando.lower() for word in ["esperar", "no sé", "quizás"]):
        return 0.3  # Orden muy ambigua o dudosa
    if all(word in comando.lower() for word in ["evacuar", "sur", "ahora"]):
        return 0.9  # Orden clara y directa
    return 0.7

def actualizar_caos_global(latencia_comando: float, claridad: float):
    """
    Actualiza el nivel global de caos. 
    El caos aumenta con la latencia (demora) y disminuye con la claridad.
    """
    # El caos aumenta si el líder se demora
    aumento_por_demora = latencia_comando * 0.8
    
    # El caos disminuye si la orden fue muy clara
    reduccion_por_claridad = (claridad - 0.5) * 5 
    
    nuevo_caos = ESTADO_GLOBAL_MOTOR.caos + aumento_por_demora - reduccion_por_claridad
    ESTADO_GLOBAL_MOTOR.caos = max(20.0, min(95.0, nuevo_caos)) # Limites seguros

def propagar_tension(agente_emisor_id: str, factor_tension_emisor: float):
    """
    Implementa la propagación de estado cruzada (el Agente A afecta a B, C, D).
    """
    # Iterar sobre todos los demás agentes
    for id_agente, agente in AGENTES_ACTIVOS.items():
        if id_agente != agente_emisor_id:
            # Los agentes reciben un porcentaje de la tensión del emisor
            agente.actualizar_tension_cruzada(factor_tension_emisor)
            print(f"DEBUG: {id_agente} afectado por {agente_emisor_id}. Tensión: {agente.tension:.2f}")

def aplicar_impacto_comando(agente: Agente, claridad: float):
    """
    Ajusta las variables locales del agente directamente afectado.
    """
    # Si la orden fue muy clara, sube la confianza y baja la tensión
    if claridad > 0.8:
        agente.confianza_lider = min(100.0, agente.confianza_lider + 5)
        agente.tension = max(0.0, agente.tension - 10)
    # Si la orden fue ambigua, cae la confianza y sube la tensión
    elif claridad < 0.5:
        agente.confianza_lider = max(0.0, agente.confianza_lider - 15)
        agente.tension = min(100.0, agente.tension + 15)