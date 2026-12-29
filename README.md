# Laboratorio de agentes

**Dentro de la Caja Negra · 02**　/　Yasmina Sosa

Queda una plaza y dos personas preguntan por ella. Si tu agente promete la misma silla dos veces, acabas de inventar el overbooking.

[Empezar el cuaderno](Cuaderno.md#es) · [English workbook](Cuaderno.md#en) · [← IA sin instrucciones](https://github.com/yassmyss/ai-from-zero)

## Ejecuta Salitre

Con Python 3.10 o posterior, abre una terminal en la carpeta descomprimida. La versión base solo usa la biblioteca estándar. En Windows puedes sustituir python por py.

```bash
python agent.py foto
python agent.py video
python agent.py radio
python agent.py danza
python -m unittest -v
python solution.py
```

| Curso ficticio | Resultado esperado | Motivo |
|---|---|---|
| foto | draft · 1 | Queda una plaza |
| video | full · 0 | Aforo completo |
| radio | review · null | Hay más confirmaciones que plazas |
| danza | unknown · null | Falta la ficha |

Abre [agent.py](agent.py) y sigue la llamada a run. baseline elige siempre el mismo recorrido. En modo modelo, Ollama propone la siguiente acción a partir de las observaciones. El programa comprueba cada propuesta y calcula las plazas. El resultado draft indica que ya se podría redactar un aviso. El programa no reserva, redacta ni envía mensajes.

```mermaid
flowchart TD
    A["Consultar curso"] --> B["Elegir acción"]
    B --> C{"¿Acción válida?"}
    C -->|No| D["Detener"]
    C -->|Lectura| E["Registrar dato"]
    E -->|Quedan pasos| B
    E -->|Límite| D
    C -->|Cierre| F["Verificar y calcular"]
```

## Añadir un modelo

Necesitas Ollama en ejecución con un modelo local compatible con respuestas estructuradas. Sustituye llama3.2 por un nombre local que aparezca en la lista. El programa usa 127.0.0.1, puerto 11434. El simulador web funciona aparte.

```bash
ollama list
python agent.py foto --model llama3.2
```

Compara tres ejecuciones con el recorrido fijo. Apunta acciones, estado y duración. Si aparece incomplete se ha pedido cerrar demasiado pronto. repeat significa que el modelo insistió en una lectura. Ante model_error revisa el servicio, el nombre del modelo y el formato de la respuesta. Hay un máximo de tres decisiones por ejecución.

## Contenedor opcional

```bash
docker build -t salitre .
docker run --rm salitre radio
```

El contenedor ejecuta el modo fijo. La integración con Ollama se practica desde el equipo anfitrión. Las pruebas automáticas usan respuestas simuladas. El contenedor y un modelo real quedan pendientes de validación en esta edición.

## Para el aula

En parejas, una persona propone acciones en el simulador y otra comprueba la traza. Intercambiad papeles al primer rechazo. Después reproducid cada caso en Python y entregad las cuatro evidencias de la práctica 16. Hay una [solución ejecutable](solution.py). RAG, MCP, frameworks, coordinación y FastAPI se trabajan como ejercicios de diseño.

## Lecturas

- [Anthropic · Flujos y agentes](https://www.anthropic.com/research/building-effective-agents)
- [Python · Estructuras de datos](https://docs.python.org/3/tutorial/datastructures.html)
- [Ollama · Chat](https://docs.ollama.com/api/chat) y [salidas estructuradas](https://docs.ollama.com/capabilities/structured-outputs)
- [Lewis et al. · Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)
- [MCP · Arquitectura](https://modelcontextprotocol.io/docs/learn/architecture)
- [FastAPI · Contenedores](https://fastapi.tiangolo.com/deployment/docker/)

## Lector interactivo

[Descargar el proyecto ZIP](https://github.com/yassmyss/ai-agents-lab/archive/refs/heads/main.zip), extraer y abrir **index.html** en el navegador. El botón EN cambia el idioma. El lector funciona sin servidor, sin analítica y sin llamadas a modelos. Guarda progreso, tema, idioma y marcadores en el navegador si este lo permite. Las respuestas escritas son temporales. Copia las que quieras conservar antes de cambiar de práctica o idioma.

## Índice · Contents

| Nº | Español | English |
|---|---|---|
| 01 | La última plaza, otra vez | The last seat, again |
| 02 | El chat que juraba haber reservado | The chat that swore it booked |
| 03 | Anatomía de una vuelta | Inside one loop |
| 04 | Python con una silla vacía | Python and the empty chair |
| 05 | Enchufar un modelo local | Plug in a local model |
| 06 | Una herramienta con llave | A tool under lock |
| 07 | Memoria de pez, por suerte | A useful short memory |
| 08 | RAG y el folleto caducado | RAG and the expired flyer |
| 09 | El bucle que se comió la tarde | The loop that ate the afternoon |
| 10 | MCP sin misterio | MCP without the mystery |
| 11 | ¿Hace falta un framework? | Do we need a framework? |
| 12 | Tres agentes y una sola silla | Three agents, one chair |
| 13 | El folleto da órdenes | The bossy flyer |
| 14 | Poner nota al agente | Grading the agent |
| 15 | Del portátil al servicio | From laptop to service |
| 16 | Proyecto · Salitre en producción simulada | Project · Salitre rehearsal |

## English quick start

Open the [workbook](Cuaderno.md#en) or download the ZIP above, extract it, open index.html and select EN. The reader runs offline. Progress is local to your browser. Written drafts clear when switching lessons or languages. Each exercise includes a worked answer. Try the final project before opening its solution.

Run `python agent.py foto` with Python 3.10+ for the fixed workflow. Run `python -m unittest -v` for tests. The optional model mode requires Ollama and a locally installed model. The simulator lets you make decisions manually. No bookings or emails are sent.

## Edición y mantenimiento

Edita [course.txt](course.txt) en pares de líneas, primero español y luego inglés. Separa con una barra vertical los siete campos de cada línea en este orden.

1. Título
2. Explicación
3. Ejercicio
4. Solución
5. Pregunta de control
6. Opción correcta
7. Distractor

Modifica [reader.html](reader.html) para cambiar la interfaz. Ejecuta `python build.py` desde la carpeta del proyecto para regenerar index.html y Cuaderno.md. Comprueba los dos idiomas antes de subir cambios.

**0.1.0 · 29 de diciembre de 2026** — Primera edición bilingüe. Casos y cifras de Salitre ficticios. Autoría editorial del proyecto · Yasmina Sosa. Sin licencia abierta asignada en esta edición.
