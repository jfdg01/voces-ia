# Cómo edita sus reels con Claude Code

- **Autor:** aidenjohnston, Instagram
- **Vídeo:** `reels-con-claude-code.mp4`, inglés, 68 s
- **Formato:** habla a cámara, con capturas de su repo encima.

## Lo que cuenta

Claude Code edita todos sus vídeos, en 7 pasos:

1. **El gancho:** un doc de 255 ganchos virales. Claude elige uno y lo compara con sus vídeos con más visitas.
2. **El corte:** WhisperX da el tiempo de cada palabra. Claude corta cada respiración, pausa y muletilla, y con una frase dicha 2 veces elige la mejor toma. La captura muestra el criterio: un hueco de más de 0,10 s se corta.
3. **Los subtítulos:** la misma transcripción, con 2 o 3 palabras en pantalla. `captions.py` tiene `MAX_WORDS = 3`, `GAP_LEAD = 0.02` y `MAX_HOLD = 2.0`.
4. **La música:** baja la canción con yt-dlp y la archiva por sensación en `music-library.md` (Hype, Uplifting, Emotional, Tense / Dark, Cool / Fun).
5. **El b-roll:** suelta archivos en una carpeta, y Claude los etiqueta y los ordena con una regla de una línea. Saca capturas de la web con Playwright, y graba su app en un simulador de iPhone.
6. **Las transiciones:** cortes secos y algún zoom, con un cambio cada 3 segundos.
7. **La llamada a la acción.**

## Lo que nos sirve

- El paso 2 automatiza la regla 3 de `tres-reglas-dialogo-voz`: WhisperX encuentra los silencios de una línea generada, y un script los corta. Con varias tomas de una línea, elige la mejor.
- El paso 5 es la forma de este flujo: soltar vídeos en `authors/` y que el agente los etiquete.
- "Algo nuevo cada 3 segundos" se repite en `tres-pasos-guion`.

## Transcripción

> [0.0] This video that you're watching, and every single other video on my page, is edited by Claude Code.
> [4.3] Here is my whole system in 60 seconds.
> [6.3] Number one, the hook. I have a document of 255 proven viral hooks.
> [10.0] Claude picks the best one for my video topic and compares them to my best performing videos.
> [13.9] Number two, rough cut. A free tool called WhisperX timestamps every single word.
> [18.2] It's able to find every breath, pause, filler word, and cut all of it.
> [21.4] If I say a line twice, it chooses the better take.
> [23.8] Number three, subtitles. Same transcript, with two or three words on screen at a time.
> [27.8] Number four, music. I paste a link, it downloads with YTDLP, files the song by feeling and vibe,
> [33.2] and is able to suggest music based on the video topic.
> [35.5] Half of my library is trending music, and the other half is random Plants vs. Zombies and anime soundtracks.
> [39.7] Number five, b-roll. I just drop files into a folder, and Claude labels and sorts everything.
> [44.1] Plus, it's able to screenshot images off of the web with an agent browser,
> [46.9] and if I need recordings of my app, a Mac mini in my dorm room runs an iPhone simulator that Claude taps through and records.
> [52.2] Number six, transitions. Hard cuts, a zoom every once in a while,
> [55.6] just making sure that things change every three seconds,
> [57.8] because people on this app have the attention span of a ham sandwich.
> [60.7] Number seven, call to action. Comment real on this video, and nothing will happen because I am too cheap for many chat.
> [65.9] Paste this video into your Claude, and tell it to make no mistakes.
