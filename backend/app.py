# backend/app.py

from fastapi import FastAPI, HTTPException
from agents.agent_models import ESTADO_GLOBAL_MOTOR, AGENTES_ACTIVOS, Agente
from backend.core.formulas import (
    actualizar_caos_global, 
    calcular_claridad_orden, 
    propagar_tension, 
    aplicar_impacto_comando
)
import time
import random
import asyncio

app = FastAPI(title="Aethel Command Core Engine")

# --- PLACEHOLDER DE LA LÓGICA DEL LLM ---
async def generar_respuesta_agente(agente: Agente, comando: str, claridad: float) -> str:
    """
    Función que simulará la llamada al LLM (GPT/Gemini).
    Aquí se usa la tensión para modular la respuesta.
    """
    # Simula latencia de la API externa
    await asyncio.sleep(0.5) 
    
    # Lógica de respuesta básica basada en la tensión
    if agente.tension > 70:
        tono = " con un tono de voz nervioso y exigente"
        contenido = f"¡Comandante, la tensión es insoportable! No puedo ejecutar eso ahora mismo."
    elif agente.confianza_lider < 40:
        tono = " con un tono de escepticismo"
        contenido = f"¿Está seguro de esa orden? Mis datos indican lo contrario."
    else:
        tono = " con profesionalismo"
        contenido = f"Orden recibida y en ejecución. Mi moral actual es {agente.moral:.1f}."

    return f"Agente {agente.id} reporta{tono}: {contenido}"


# --- ENDPOINTS ---

@app.get("/estado")
def get_estado_global():
    """Muestra el estado actual del motor y todos los agentes."""
    
    # Asegúrate de actualizar el tiempo transcurrido
    ESTADO_GLOBAL_MOTOR.tiempo_transcurrido = time.time() - ESTADO_GLOBAL_MOTOR.tiempo_inicio
    
    estado_agentes = {id: a.dict() for id, a in AGENTES_ACTIVOS.items()}
    return {
        "global": ESTADO_GLOBAL_MOTOR.dict(),
        "agentes": estado_agentes
    }

@app.post("/comando/{agente_target_id}")
async def recibir_comando(agente_target_id: str, comando: str):
    """
    Endpoint principal para enviar un comando al simulador.
    """
    if agente_target_id not in AGENTES_ACTIVOS:
        raise HTTPException(status_code=404, detail="Agente no encontrado.")
        
    agente = AGENTES_ACTIVOS[agente_target_id]
    
    # 1. Medir Latencia (para la lógica de caos)
    # Aquí usarías un timestamp del frontend para medir el tiempo real, 
    # pero usamos el tiempo total transcurrido como proxy simple:
    latencia_comando = (time.time() - ESTADO_GLOBAL_MOTOR.tiempo_transcurrido) * 0.1 # Simplificación
    
    # 2. Análisis del Comando
    claridad_orden = calcular_claridad_orden(comando)

    # 3. Actualizar el Motor de Caos Global
    actualizar_caos_global(latencia_comando, claridad_orden)
    
    # 4. Aplicar Impacto Directo en el Agente Objetivo
    aplicar_impacto_comando(agente, claridad_orden)
    
    # 5. Generar Respuesta (La llamada al LLM)
    respuesta = await generar_respuesta_agente(agente, comando, claridad_orden)

    # 6. Propagar la Tensión Cruzada (El reto de la armonía)
    # Usamos la tensión actual del agente como factor de propagación.
    propagar_tension(agente_target_id, agente.tension)

    # 7. Actualizar el estado global con el último evento
    ESTADO_GLOBAL_MOTOR.ultima_orden_global = f"{agente_target_id}: {comando}"
    
    return {
        "agente": agente_target_id,
        "claridad": f"{claridad_orden:.2f}",
        "caos_global": f"{ESTADO_GLOBAL_MOTOR.caos:.2f}",
        "respuesta": respuesta
    }