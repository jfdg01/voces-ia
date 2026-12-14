# Qué hace bueno un diálogo para voz

Ticket jfdg01/voces-ia#2, del mapa #1. Fecha de las lecturas: 2026-12-14.

Convención: **[Comprobado]** es lo que una fuente primaria dice, con su enlace. **[Opinión]** es una inferencia mía o de una fuente secundaria, y no entra en el guion sin una prueba a ciegas.

## Resumen

1. Las 3 reglas del vídeo de 3ddamien son compatibles con las guías oficiales, salvo en las pausas: los proveedores dan una vía para pedirlas, así que "no pedir pausas" es una elección a probar, y no una regla del motor.
2. Una Marca es una traducción de la Intención, y la Intención funciona mejor como verbo de acción dirigido al otro personaje ("acusar", "tranquilizar") que como adjetivo de emoción ("enfadado").
3. Una Línea lleva una emoción primaria y a lo sumo 2 o 3 Marcas, que no se contradicen. Más marcas en una línea corta degradan la salida.
4. Una Marca va al principio de la frase que controla, y debe encajar con la voz y con el texto.
5. EmergentTTS-Eval da la mejor Batería lista para copiar: 6 categorías, 1645 casos en inglés, con 4 niveles de dificultad por caso. El dataset no declara licencia.
6. Para risa, susurro y otras vocalizaciones, NVBench (45 tipos, inglés y chino) y Expresso (26 estilos) completan la Batería. Expresso es CC BY-NC 4.0.
7. Ningún benchmark mide "la personalidad": esa parte la mide la Escena de la prueba a ciegas.

## 1. Las reglas de guion para voz

### 1.1 Las 3 reglas del vídeo de 3ddamien

No pude localizar el vídeo: una búsqueda web no devolvió ninguna fuente de 3ddamien. Las 3 reglas vienen del mapa #1, sin verificar contra el vídeo. [Comprobado: la búsqueda no halló el vídeo.]

| Regla | Qué dicen las guías oficiales | Veredicto |
|---|---|---|
| 2 emociones concretas entre corchetes por línea | Fish Audio: una emoción primaria por frase, hasta 3 combinadas, sin opuestas. Inworld TTS-2: combina al menos 2 dimensiones (ánimo, ritmo, volumen, estilo). | Apoyada |
| Cada línea responde a la anterior repitiendo una palabra suya | Ninguna guía lo menciona. ElevenLabs pide "contexto emocional claro" y "patrones de habla naturales". Gemini admite reacciones breves (`\|oh really?\|`) dentro de un turno. | Sin apoyo oficial. Es oficio de guion (ver 1.3). Se prueba. |
| No pedir pausas al motor: generar limpio y cortar a mano | ElevenLabs v3 y v4 no admiten SSML `<break>`, y avisa de que muchos break tags causan inestabilidad. Pero propone puntos suspensivos, saltos de línea y `[pause]`. Gemini tiene `<short pause>`. Fish tiene `[break]`. | Parcial. Evitar `<break>` está apoyado. Evitar toda pausa es una elección del vídeo. |

Fuentes:
- ElevenLabs, [best practices](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices): "Eleven v4 and Eleven v3 do not support SSML break tags"; "Using too many break tags in a single generation can cause instability"; "Use natural speech patterns, proper punctuation, and clear emotional context".
- ElevenLabs, [audio tags](https://elevenlabs.io/blog/v3-audiotags): sustituir `<break>` por puntos suspensivos, salto de línea o `[pause]`.
- Fish Audio, [emotions](https://docs.fish.audio/developer-guide/core-features/emotions): "one primary emotion per sentence", máximo 3 combinadas, evitar combinaciones en conflicto.
- Inworld TTS-2 vía Runware, [voice direction](https://runware.ai/docs/models/inworld-tts-2/guides/voice-direction.md): "combine at least two dimensions".
- Gemini, [speech generation](https://aistudio.google.com/docs/speech-generation): `<short pause>`, `|reaction|`.

### 1.2 Lo que dicen los proveedores

Cada guía fija una sintaxis distinta de Marca. Eso confirma la capa de marcas del glosario: la capa de texto no se puede compartir tal cual.

| Motor | Sintaxis | Reglas oficiales |
|---|---|---|
| ElevenLabs v3/v4 | `[whispers]`, `[sad]`, en lenguaje natural | Etiquetas explícitas dan resultados más predecibles que el contexto solo. "Match tags to your voice's character and training data". Mayúsculas dan énfasis y puntos suspensivos dan peso. En un guion multipersonaje, empieza cada línea con una etiqueta, etiqueta al hablante, y marca interrupciones con `[interrupting]`, `[overlapping]` y una raya. Para un guion cargado de etiquetas, una voz con rango emocional amplio: si la etiqueta se lee en voz alta, la voz no sirve para esa entrega. |
| Fish Audio S2 | `[happy]`, apilables `[sad][whispering]`, texto libre | La Marca al principio de la frase. "Don't overuse emotion tags in short text". Espaciar los cambios emocionales. |
| Inworld TTS-2 | `[speak cheerfully]` hacia delante hasta la siguiente etiqueta | Prosa, no palabras clave: "like you're confiding in a close friend late at night" mejor que "intimate". Una etiqueta alegre sobre un texto sombrío degrada la salida. Cambia de etiqueta solo en cambios reales de ánimo. Mayúsculas en 1 o 2 palabras por frase como mucho. Texto largo con puntuación natural suena mejor que fragmentos cosidos. |
| Gemini TTS | campo `style` por turno, y `<laugh>`, `<sigh>` en línea | El texto va literal. Las emociones que duran todo un turno van en `style`. Si la emoción cambia, separa el guion en turnos con `style` distinto. Las notas de director largas son "la causa más común de deriva de voz". |
| OpenAI gpt-4o-mini-tts | parámetro `instructions` en prosa | Controla acento, expresividad, entonación, imitaciones, ritmo, tono y susurro. El propio doc lo declara obsoleto, y se apaga el 6 de enero de 2027. |
| Dia (local) | `[S1]`/`[S2]`, `(laughs)` | Alterna `[S1]` y `[S2]`. Una entrada de menos de 5 s suena antinatural, y una de más de 20 s va demasiado rápida. Los no verbales con moderación: "may cause weird artifacts". Licencia Apache-2.0. |

Fuentes: [ElevenLabs best practices](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices), [ElevenLabs audio tags](https://elevenlabs.io/blog/v3-audiotags), [Fish Audio](https://docs.fish.audio/developer-guide/core-features/emotions), [Inworld TTS-2](https://runware.ai/docs/models/inworld-tts-2/guides/voice-direction.md), [Gemini](https://aistudio.google.com/docs/speech-generation), [OpenAI](https://developers.openai.com/api/docs/guides/text-to-speech), [Dia](https://github.com/nari-labs/dia).

Las páginas se leyeron con un extractor que resume: las citas textuales son las que devolvió la herramienta, y conviene comprobarlas en la página antes de copiarlas a un doc.

**Lo que se repite en todas las guías [Comprobado]:**
- La Marca encaja con el texto y con la voz.
- Pocas marcas por línea, sin contradicciones.
- La puntuación natural (puntos suspensivos, mayúsculas, rayas) hace parte del trabajo de la prosodia.
- Una línea completa suena mejor que un fragmento.

**Una tensión [Comprobado]:** ElevenLabs pide una etiqueta al comienzo de cada línea de diálogo, y Fish e Inworld piden pocas etiquetas y solo en cambios reales. La prueba a ciegas del mapa decide cuál da más naturalidad.

### 1.3 El oficio del guion, del doblaje y de la dirección de actores

Las fuentes de esta parte son secundarias: una búsqueda web no devolvió los libros. Todo es **[Opinión]** hasta contrastarlo con el libro.

- **Verbos de acción, no emociones.** Judith Weston, *Directing Actors* (1996), según resúmenes: el director da al actor algo que hacer a otro ("castigarlo", "seducirla", "tranquilizarla"), porque el actor controla lo que hace y no lo que siente. Se evita pedir un resultado ("sé sexy", "estás enfadado"). Resúmenes: [scriptreader.ai](https://scriptreader.ai/guides/directing-actors-weston), [USC, directing with action verbs](https://scalar.usc.edu/works/experiments-in-game-based-pedagogy/directing-with-action-verbs-flat).
- **Objetivo y acción.** Desde Stanislavski, el objetivo es lo que el personaje quiere, y la acción es el verbo con el que lo busca, dirigido a otro personaje. Resumen: [glosario del currículo de Western Australia](https://k10outline.scsa.wa.edu.au/home/teaching/curriculum-browser/the-arts/arts-overview/glossary/action).
- **Subtexto.** El actor decide por qué el personaje dice la línea; lo que se dice y lo que se quiere no coinciden. Fuente: el mismo tipo de resumen secundario.

Aplicación al proyecto [Opinión]:
- Una Intención escrita como "sorprendido, se le escapa la risa" ya es una instrucción de resultado. Una forma más playable es el verbo y el destinatario: "desarmarla con una broma", "quitarle hierro", "acusarlo sin levantar la voz".
- La Marca se deriva de la Intención, y no al revés: el verbo da el subtexto, y la Marca fija la entrega que un Motor puede pintar (`[whispers]`, `[laughs]`).
- La regla de repetir una palabra de la réplica anterior es una técnica de escritura de diálogo (eco) que hace que una línea responda a la anterior. Es plausible, y ninguna fuente que leí la prueba.
- Una Escena con 2 personajes que quieren cosas opuestas da conflicto, y el conflicto da personalidad en la voz: hipótesis para la Escena de la prueba.

Pendiente de una fuente primaria: el doblaje (sincronía, esfuerzo vocal, respiraciones). No encontré una fuente primaria en esta pasada.

## 2. Benchmarks públicos para copiar una Batería

### 2.1 EmergentTTS-Eval (el principal)

- Paper: Manku et al., [arXiv 2505.23009](https://arxiv.org/abs/2505.23009), NeurIPS 2025 (datasets and benchmarks). Paper en CC BY 4.0.
- Código: [boson-ai/EmergentTTS-Eval-public](https://github.com/boson-ai/EmergentTTS-Eval-public), Apache-2.0.
- Datos: [bosonai/EmergentTTS-Eval en Hugging Face](https://huggingface.co/datasets/bosonai/EmergentTTS-Eval). 1645 filas en Parquet, 1,19 GB con el audio de referencia, columnas `category`, `text_to_synthesize`, `evolution_depth`, `language` (solo `en`), `audio`.
- **Licencia de los datos: no declarada.** La tarjeta de Hugging Face y la API del dataset no llevan etiqueta de licencia. El mapa dice que la licencia no filtra por ahora, pero un texto copiado a un doc público merece un aviso. [Comprobado: la API de Hugging Face no devuelve ninguna.]

Categorías ([paper](https://arxiv.org/html/2505.23009v1)), y un ejemplo de cada una sacado del dataset:

| Categoría | Casos | Qué mide | Ejemplo (profundidad 0) |
|---|---|---|---|
| Emotions | 280 | Un diálogo narrado que sube una emoción y luego pasa a otra | "A surge of anger flashed across the face of Matthew, as he bellowed, "You have crossed the line this time, and I won't stand for it any longer! Get out!"" |
| Paralinguistics | 280 | Interjecciones, onomatopeyas, énfasis, ritmo, tartamudeo | ""Aha! Now I understand," said Staff Sgt. Miller, piecing together the evidence. "The culprit left this behind. Phew."" |
| Questions | 280 | Entonación interrogativa frente a declarativa | "There is another aircraft still in the air???" |
| Syntactic Complexity | 280 | Frases de camino de jardín, subordinadas anidadas, homógrafos | "Time flies like an arrow; fruit flies like a banana." |
| Foreign Words | 280 | Frases idiomáticas de 15 idiomas dentro de texto inglés | "...a mélange of styles, from German Expressionism to French Impressionism, capturing the Zeitgeist..." |
| Complex Pronunciation | 245 | Correos, URLs, direcciones, fórmulas, unidades, trabalenguas | "The experimental alloy costs $1,890/kg with a tensile strength of 1,250±5 MPa..." |

- Cada caso tiene profundidad 0 a 3: la profundidad 3 es la versión más difícil del mismo caso, escrita por Gemini 2.5 Pro. Esa es una Batería con escalones de dificultad lista para usar.
- El juez es Gemini 2.5 Pro frente a gpt-4o-mini-tts (voz Alloy). El paper reporta una correlación de Spearman de 90,5 % con los humanos.
- Límites [Opinión]: es solo inglés, las líneas son prosa narrada con comillas y no un diálogo entre 2 personajes, y no usa Marcas. Se copian los textos y se reescriben como Líneas con Intención. Solo Emotions toca la personalidad; las demás categorías miden pronunciación y prosodia. Las categorías del glosario (emoción fuerte, risa, susurro, pregunta, cambio de emoción) se alimentan sobre todo de Emotions, Paralinguistics y Questions.

### 2.2 NVBench (vocalizaciones no verbales)

- Paper: [arXiv 2604.16211](https://arxiv.org/html/2604.16211v2). Proyecto: <https://lmxue.github.io/NVBench/>.
- 45 tipos en 6 categorías: respiratorias (10), garganta y fisiológicas (7), espectro de la risa (7), espectro del llanto (5), vocalizaciones emocionales (7), orales y varias (9). Incluye risa en 7 grados (`chuckle`, `giggle`, `laugh`, `laugh harder`, `start laughing`, `stifled laugh`, `burst of laughter`) y el susurro.
- 2250 instancias en inglés y 2250 en chino, 50 por tipo. Campos `text`, `text_with_nvv`, `caption_with_nvv`, `nvv_list`.
- Licencia: no declarada en la página del paper (solo la del arXiv). Comprobar en el proyecto antes de copiar.
- Sirve para las categorías "risa" y "susurro" de la Batería, y para un tier 3 en chino.

### 2.3 Expresso (estilos expresivos)

- [Página del proyecto](https://speechbot.github.io/expresso/), de Meta. 4 hablantes. Lectura en 8 estilos (`confused`, `default`, `enunciated`, `happy`, `laughing`, `narration`, `sad`, `whisper`) y diálogo improvisado en 26 estilos (`angry`, `awe`, `bored`, `calm`, `disgusted`, `fearful`, `sarcastic`, `sleepy`, `sympathetic`, `non-verbal`, `singing`...).
- Licencia CC BY-NC 4.0. La página es inconsistente en las horas (40 en el resumen, 45,9 en la tabla).
- Es un dataset de audio para resíntesis, y no una lista de textos a evaluar: su valor para el proyecto es la lista de estilos como vocabulario de Intención y, quizá, una fuente de Referencias expresivas. [Opinión]

### 2.4 Otros, vistos y descartados

- [Seed-TTS-eval](https://github.com/BytedanceSpeech/seed-tts-eval): test de clonación zero-shot de Common Voice (inglés) y DiDiSpeech-2 (chino), con un conjunto "hard case" en chino que el README no describe. Mide WER y similitud de hablante, y no emoción. Licencia no declarada. Útil solo para la pronunciación del tier 3.
- [NV-Bench](https://arxiv.org/pdf/2603.15352), [NVSpeech](https://arxiv.org/pdf/2508.05385) y [NonverbalTTS](https://arxiv.org/pdf/2507.13155): corpus de vocalizaciones no verbales, vistos solo por el resumen de una búsqueda, sin comprobar licencia ni datos.

## 3. Propuesta para el guion [Opinión, a probar en la prueba a ciegas]

1. La capa de texto lleva por Línea: personaje, texto, y una Intención escrita como verbo de acción con destinatario ("desarmarla con una broma"), con un adjetivo emocional solo como apoyo.
2. La capa de marcas traduce cada Intención a la sintaxis de cada Motor, con 1 emoción primaria y hasta 2 o 3 Marcas sin contradicción, al principio de la frase. Un Motor que no usa Marcas en el texto (Gemini usa `style`, OpenAI usa `instructions`) recibe la Intención fuera del texto.
3. La Batería copia, por categoría del glosario: emoción fuerte y cambio de emoción de Emotions, risa y susurro de NVBench y Paralinguistics, pregunta de Questions. Se toman los casos de profundidad 0 y 3 para ver la caída de cada Motor.
4. La Escena de 2 personajes se escribe con los 3 trucos como variantes a probar: eco de una palabra, sin pausas pedidas, y una variante con `[pause]` o puntos suspensivos. La prueba a ciegas decide.
5. Las Líneas van en frases completas, de unos 5 a 20 segundos de audio, sin fragmentos cosidos.

## 4. Lo que queda sin comprobar

- El contenido del vídeo de 3ddamien.
- Los libros de Weston y de Stanislavski (solo resúmenes), y toda la parte de doblaje.
- La licencia de los datos de EmergentTTS-Eval, NVBench y Seed-TTS-eval: ninguna la declara. Un correo a los autores lo cerraría.
- Si los motores locales (Dia, Fish, otros) siguen estas guías igual de bien: solo se leyó su documentación, no se probaron.
