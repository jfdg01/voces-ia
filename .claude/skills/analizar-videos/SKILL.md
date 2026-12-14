---
name: analizar-videos
description: Etiqueta, analiza y extrae lo útil de los vídeos que el dueño suelta en `authors/<autor>/`, y lo lleva a las issues. Úsala cuando el dueño dice que hay vídeos nuevos en `authors/`, o pide analizar un vídeo.
---

# Analizar los vídeos de `authors/`

Un vídeo nuevo es un `.mp4` de `authors/<autor>/` sin su `.md` al lado. Los `.mp4` quedan fuera de git, y las notas entran.

## 1. Analizar

```
uv run .claude/skills/analizar-videos/analizar.py authors/<autor>/*.mp4
```

El script da la transcripción con tiempos, con Whisper `large-v3` en la GPU y el idioma detectado solo. También deja mosaicos de fotogramas, uno cada 3 s, en `/tmp/analizar-videos/<vídeo>/`. Mira cada mosaico: el texto en pantalla, los prompts y los parámetros de las capturas no están en el audio.

## 2. Etiquetar

Renombra cada vídeo con un slug en español de lo que cuenta, como `tres-reglas-dialogo-voz.mp4`.

## 3. Extraer

Escribe `authors/<autor>/<slug>.md`, con la forma de las notas que ya existen:

- **Lo que cuenta:** las afirmaciones y los datos concretos del vídeo, con lo que muestran sus capturas.
- **Lo que nos sirve:** cada hallazgo, con la issue que toca o con el choque con una decisión del mapa (#1). Usa los términos de `GLOSSARY.md`.
- **Transcripción:** la salida del script, como cita.

## 4. Llevar al flujo

Cada hallazgo de **Lo que nos sirve** va a un sitio, con la skill `issues`:

- un comentario en la issue abierta que cubre su tema;
- una hija nueva del mapa con `wayfinder:grilling` y `needs-triage`, para una decisión que la prueba no tiene;
- ninguno, si repite lo que el mapa ya sabe.

El comentario o la issue enlaza la nota del vídeo. La entrega al dueño nombra cada salida.
