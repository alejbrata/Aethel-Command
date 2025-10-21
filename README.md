# 🛡️ Aethel Command: Motor de Simulación de Liderazgo Cognitivo en Crisis

Aethel Command es un **Simulador Multi-Agente de Gestión de Catástrofes** diseñado para entrenar el **Liderazgo Cognitivo y Emocional bajo Presión**. Este proyecto es el Trabajo de Fin de Máster (TFM) en Ingeniería y Desarrollo de Soluciones de IA Generativa.

El sistema rompe con la simulación tradicional al introducir la **Lógica del Caos**: los agentes de IA interactúan entre sí, propagando la tensión, la desinformación y la iniciativa, obligando al Comandante (el usuario) a tomar decisiones de vida o muerte en tiempo real.

## 🎯 Tesis Central

Demostrar la viabilidad técnica y la superioridad formativa de un **Motor de Estado Multi-Agente** impulsado por IA Generativa para simular la fricción y la imprevisibilidad del comportamiento humano en entornos de alto estrés, con costes controlados y alta escalabilidad.

## ⚙️ Arquitectura Técnica (MVP - Foco del TFM)

El proyecto está construido bajo una arquitectura modular para separar el núcleo de la lógica de la interfaz.

* **Backend (Motor):** Python 3.x, **FastAPI** (para gestionar la latencia asíncrona y la lógica del caos).
* **Agentes:** Implementación de modelos **Multi-Agente** con variables de estado locales (`Tensión`, `Moral`, `Confianza`) para permitir la **interacción cruzada**.
* **Inteligencia:** Uso de **LLMs (GPT/Gemini)** y **RAG** (Retrieval-Augmented Generation) para validar las órdenes del líder contra protocolos oficiales almacenados en una base vectorial.
* **Multimodalidad:** Integración estratégica de **ASR (Whisper)** para la entrada de voz y **TTS Premium/Básico** para la salida de audio de los agentes, además de contenido visual introductorio generado por IA.
* **DevOps:** Contenerización con **Docker** y preparación para **MLOps** (despliegue y monitorización de la solución).

## 🚀 Instalación y Ejecución

**Prerrequisitos:** Python 3.10+, Docker (opcional), Clave API de tu LLM preferido (OpenAI/Gemini).

1.  **Clonar el Repositorio:**
    ```bash
    git clone [https://github.com/alejbrata/Aethel-Command.git](https://github.com/alejbrata/Aethel-Command.git)
    cd Aethel-Command
    ```

2.  **Crear y Activar el Entorno Virtual:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instalar Dependencias:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Configuración de Entorno:**
    Crea un archivo `.env` en el directorio raíz para almacenar tus claves API (p.ej., `OPENAI_API_KEY=tu_clave`).

5.  **Ejecutar el Servidor (FastAPI):**
    ```bash
    uvicorn backend.app:app --reload
    ```
    El motor estará accesible en `http://127.0.0.1:8000`.

## 🤝 Contribución

Este proyecto está abierto a ideas y sugerencias. Si tienes alguna idea para mejorar la lógica del caos o la propagación de la tensión, por favor, abre un *issue* en este repositorio.