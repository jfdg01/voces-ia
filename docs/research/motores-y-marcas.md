# Qué motores entran en el tier 1 y cómo marca la emoción cada uno

Ticket: jfdg01/voces-ia#3 (mapa #1). Fecha de la investigación y de todos los accesos: 2026-12-14.

## Cómo leer este informe

- **Comprobado** es un hecho que una página primaria (docs del motor, model card, README, página del ranking) dice. **Reportado** es un hecho de un tercero (blog, agregador, reseller). **Opinión** es una inferencia mía.
- Las páginas se leyeron con una herramienta que resume. La sintaxis exacta de una Marca se prueba en una llamada real antes de escribir el guion.
- Los rankings de Artificial Analysis no llevan fecha de captura en la página: la fecha es la del acceso (2026-12-14). Los números se mueven: el post de lanzamiento de Fish S3 Pro (2026-12-02) da 1342 para S3 Pro y la tabla de hoy da 1337.
- El ranking de Hugging Face TTS Arena V2 no se pudo leer (la página carga el ranking por JavaScript). Hugging Face dice que solo 16 de 92 modelos de Artificial Analysis son de pesos abiertos, y lanzó el 2026-09-30 un Open TTS Leaderboard con métricas objetivas, no votos ([blog](https://huggingface.co/blog/open-tts-leaderboard), vía resumen de buscador, reportado). No se usa.

## Los dos rankings ciegos de Artificial Analysis

Artificial Analysis tiene dos arenas, y la diferencia importa para esta prueba:

- **Provider voice:** cada motor usa sus propias voces. Mide el motor con su mejor voz. [Tabla](https://artificialanalysis.ai/text-to-speech/leaderboard), [solo pesos abiertos](https://artificialanalysis.ai/text-to-speech/leaderboard/provider-voice/open-weights). Accedido 2026-12-14.
- **Controlled voice:** los motores clonan las mismas 8 voces (4 US, 4 UK). Mide lo que hace esta prueba (clonar la Referencia de un Personaje). [Tabla](https://artificialanalysis.ai/text-to-speech/leaderboard/controlled-voice). Accedido 2026-12-14.

Los dos miden naturalidad general de oído. Ninguno mide la emoción pedida ni los sonidos no verbales: eso lo mide la prueba a ciegas del proyecto.

## Resumen por motor

Elo P = provider voice, Elo C = controlled voice, con el intervalo del 95 % cuando es relevante. "Cl" = clona desde una Referencia, "Dis" = diseña desde una Descripción de voz.

| Motor | Tipo | Elo P / Elo C | Precio | Cl / Dis | Multi-hablante | Licencia (informativa) |
|---|---|---|---|---|---|---|
| Qwen-Audio-3.1-TTS-Plus (Alibaba) | pago | 1355 / 1214 | 19,31 USD por 1M car. (AA); 30 USD (OpenRouter) | Cl y Dis | no documentado | cerrada |
| QwenAudio4-TTS-Preview | pago | n/d / 1260 | 19,31 USD por 1M car. (AA) | no comprobado | no comprobado | cerrada |
| Eleven v4 / v4 Turbo | pago | 1341 / 1157 (Turbo 1346 / 1156) | 80 / 40 USD por 1M car.; plan Starter 6 USD (primer mes 1 USD) | Cl y Dis | sí (`Speaker 1:` con voz por hablante) | cerrada |
| Fish Audio S3 Pro | pago | 1337 / 1176 | 15 USD por 1M bytes UTF-8; plan Plus 11 USD/mes | Cl y Dis (`voice-design-1`) | sí, en una petición | cerrada (solo API) |
| Seed TTS 3.0 (ByteDance) | pago | n/d / 1213 | 20 USD por 1M car. (reportado) | Cl | no comprobado | cerrada |
| Gemini 3.8 Flash TTS | pago | 1286 / 1053 | no comprobado | Cl y Dis | sí, 2 hablantes | cerrada |
| Cartesia Sonic 3.6 | pago | 1296 / 1157 | 49 USD por 1M car.; plan Pro 5 USD | Cl (Dis no comprobado) | no comprobado | cerrada |
| MiniMax Speech 2.8 HD | pago | 1171 / 1029 | 100 USD por 1M car. (reportado, discrepa) | Cl y Dis | no comprobado | cerrada |
| Fish Audio Drama 3 | local y API | 1280 / 1071 | local gratis; API 15 USD por 1M bytes | Cl (Dis no documentado) | sí, hasta 16 (`<|speaker:N|>`) | Fish Audio Community License |
| Ming-3.0-tts (Ant Group) | local | 1175 / 1072 | gratis | Cl y Dis | sí (`podcast`, solo modelo `tiny`) | MIT |
| Higgs TTS 3 (Boson) | local | 1031 (Higgs Audio V3) / 962 | gratis | Cl (Dis no) | no documentado | no comercial |
| IndexTTS2 / 2.5 (bilibili) | local | no está en AA | gratis | Cl (la emoción sale de otro clip, un vector o un texto) | no | bilibili Model Use License |
| Step Audio EditX (StepFun) | local | 1098 (P) | gratis | Cl | no | Apache 2.0 (código) |
| Breeze TTS 2 | local | 1230 / 1016 | gratis | no comprobado | no comprobado | pesos no comerciales |
| Voxtral TTS (Mistral) | local y API | 1095 / 1003 | API 0,016 USD por 1k car. | Cl solo en la API (reportado) | no comprobado | CC BY-NC 4.0 |
| Kokoro 82M | local | 1059 / n/d | gratis | no clona | no | no comprobado |
| Chatterbox | local | 1021 / 934 | gratis | Cl | no | MIT, retirado en 2026-08 |
| VibeVoice 1.5B | local | 955 / n/d | gratis | no comprobado | hasta 4 | código de TTS retirado del repo |

Fuentes de las filas: Elo y precio de AA en las 3 tablas de arriba; el resto, en cada sección.

## Motores de pago

### ElevenLabs Eleven v4 y v4 Turbo

- Ranking: provider 1341 (v4) y 1346 (Turbo); controlled 1157 y 1156. Eleven v3 (2026-02) baja a 1197 y 1072. AA, 2026-12-14. Comprobado.
- Precio de API: 0,08 USD por 1k caracteres (v4) y 0,04 (Turbo). Plan Starter 6 USD/mes (primer mes 1 USD) con 75k caracteres de v4 y 150k de Turbo; Creator 22 USD/mes (primer mes 11 USD) con 275k y 550k. [Precios de API](https://elevenlabs.io/pricing/api), 2026-12-14. Comprobado. El plan Starter incluye Instant Voice Cloning y Voice Design ([precios](https://elevenlabs.io/pricing)); los planes de pago se cancelan al mes.
- Marcas: corchetes con lenguaje natural, antes o después del texto. [Guía de v4](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/best-practices), 2026-12-14. Comprobado.
  - Emoción y entrega: `[sarcastic]`, `[curious]`, `[excited]`, `[crying]`, `[mischievously]`, `[whispers]`.
  - No verbales: `[laughs]`, `[laughs harder]`, `[sighs]`, `[exhales]`, `[snorts]`, `[gulps]`.
  - Pausas con puntos suspensivos, énfasis con mayúsculas. La guía avisa de que v4 puede leer una marca ambigua como efecto de sonido: describe la voz (`[low, gravelly voice]`).
  - Ejemplo: `[whispers] I never knew... [sighs] it was you.`
- Multi-hablante: la guía muestra `Speaker 1:` y `Speaker 2:` con una marca por línea y una voz de la Voice Library por hablante. Comprobado. La API Text to Dialogue no se pudo leer.
- Voz: clona (Instant Voice Cloning, 1-2 minutos de muestra) y diseña (Voice Design con v4, que la página admite peor que en modelos anteriores). [Doc de v4](https://elevenlabs.io/docs/overview/capabilities/text-to-speech/eleven-v4), 2026-12-14. Comprobado.

### Fish Audio S3 Pro

- Ranking: provider 1337, controlled 1176. AA, 2026-12-14. Comprobado. S3 Pro es solo API y salió el 2026-12-02 ([blog](https://fish.audio/blog/fish-audio-s3-pro/)).
- Precio: 15 USD por 1M bytes UTF-8, 1M bytes son unas 12 horas de inglés ([búsqueda con cita de la doc de Fish](https://docs.fish.audio/developer-guide/models-pricing/pricing-and-rate-limits), reportado; la página de precios no se pudo leer). Plan Plus 11 USD/mes con 250k créditos y uso comercial; el plan Free es no comercial ([precios](https://fish.audio/pricing/), 2026-12-14, comprobado). `s3-pro-free` corre el mismo modelo gratis con límite de uso justo ([doc de la API](https://docs.fish.audio/api-reference/endpoint/openapi-v1/text-to-speech), comprobado).
- Marcas ([referencia de emoción](https://docs.fish.audio/api-reference/emotion-reference), 2026-12-14, comprobado):
  - Corchetes con descripción libre, no limitada a un conjunto fijo. 24 emociones básicas y 25 avanzadas. Mejor al principio de la frase.
  - No verbales: `[laughing]`, `[chuckling]`, `[sighing]`, `[gasping]`, `[clear throat]`. Pausas `[break]` y `[long-break]`.
  - S3 Pro y Drama 3 añaden etiquetas pareadas que afectan solo a lo que envuelven: `<whisper>Go on without me.</whisper>`.
  - Ejemplo: `[sad][whispering] I miss you so much.`
- Multi-hablante en una petición: sí. Clona de un clip; `voice-design-1` crea una voz desde una descripción ([doc](https://docs.fish.audio/), comprobado).

### Qwen-Audio-3.1-TTS-Plus (Alibaba)

- Ranking: el primero en provider (1355) y el segundo en controlled (1214) entre los que hay en producción. AA, 2026-12-14. Comprobado. QwenAudio4-TTS-Preview (2026-12) lidera controlled con 1260, sin documentación leída.
- Precio: 19,31 USD por 1M caracteres según AA; 30 USD según [OpenRouter](https://openrouter.ai/qwen/qwen-audio-3.1-tts-plus) y 0,03 USD por 1k en fal (reportado, discrepan). Sin plan mensual: se paga por uso en Model Studio.
- Marcas ([guía de Model Studio](https://help.aliyun.com/en/model-studio/non-realtime-tts-user-guide), 2026-12-14, comprobado):
  - Etiquetas de control entre corchetes que valen hasta la siguiente etiqueta: `[excited]`, `[serious]`. Etiquetas no verbales que insertan un sonido sin cambiar el estilo: `[laughing]`, `[sighing]`.
  - Parámetro `instruction` en `input`, en lenguaje natural (ejemplo de la doc: `Speak in Dutch, slowly and clearly.`), con el mismo idioma que el texto.
  - Ejemplo: `[excited]What a beautiful day![laughing]Let us go outside and have some fun!`
- Clona desde una muestra y diseña desde una descripción (los voces diseñadas no admiten dialectos). Multi-hablante no documentado en esa página. El modelo Plus está en las regiones Pekín y Singapur; Fráncfort solo tiene el modelo Flash. Comprobado. Que Singapur sea accesible desde España no se comprobó.

### Otros de pago (reserva)

- **Gemini 3.8 Flash TTS:** provider 1286, controlled 1053 (baja a rango 29). Estilo en lenguaje natural por turno (`speech_metadata.style`, ejemplo "whispered urgently"), etiquetas con ángulos `<laugh>`, `<sigh>`, `<short pause>`, hasta 2 hablantes por petición, clonado y diseño de voz ([doc](https://aistudio.google.com/docs/speech-generation), 2026-12-14, comprobado). Precio no comprobado. Su lugar es la reserva: la naturalidad con la voz clonada es floja.
- **Cartesia Sonic 3.6:** provider 1296, controlled 1157. Emoción solo en inglés y en beta: `<emotion value="angry"/> texto` o `generation_config.emotion`, unos 50 valores (primarios: neutral, calm, angry, content, sad, scared), y `[laughter]` como no verbal ([doc](https://docs.cartesia.ai/build-with-cartesia/sonic-3/volume-speed-emotion), comprobado). Plan Pro 5 USD/mes, 100k créditos, 1 crédito por carácter, clonado instantáneo desde Pro ([precios](https://cartesia.ai/pricing), comprobado). Un solo no verbal y emoción como etiqueta de bloque: menos fino que ElevenLabs o Fish.
- **Seed TTS 3.0 (ByteDance):** controlled 1213 (tercero). Más de 80 etiquetas de control (emoción, respiración, risa, suspiro), según prensa de lanzamiento del 2026-12-01 ([TechNode](https://technode.com/2026/12/02/bytedance-launches-seed-tts-3-0-with-more-than-1000-voices/), reportado). Sin doc oficial leída ni acceso internacional comprobado (Volcengine está orientado a China): no entra.
- **MiniMax Speech 2.8 HD:** provider 1171, controlled 1029. Etiquetas `(laughs)`, `(sighs)`, `(gasps)` y parámetro de emoción, según reventas ([Atlas Cloud](https://www.atlascloud.ai/models/minimax/speech-2.8-hd), reportado). Precio de 100 USD por 1M caracteres en AA. Cuesta 100 USD por 1M caracteres y queda detrás de motores de pago más baratos: no entra.
- **Simba 3.5 (Speechify):** provider 1296, controlled 1180, 6,58 USD por 1M caracteres. Su propia página de build dice que acepta etiquetas de emoción pero no las aplica en 3.5 ([changelog](https://docs.speechify.ai/build/changelog), vía resumen de buscador, reportado). Por eso no entra: la prueba mide la emoción pedida.
- **OpenAI gpt-4o-mini-tts:** la instrucción de estilo va en un parámetro `instructions` en lenguaje natural, sin etiquetas inline; 0,60 USD por 1M de entrada y 12 USD por 1M de salida ([doc](https://developers.openai.com/api/docs/models/gpt-4o-mini-tts), vía resumen de buscador). No aparece en el top 40 de AA. No entra.
- **Hume Octave:** fuera. Hume dice que retiró la API de TTS Octave y EVI desde el 2026-11-13 ([hume.ai](https://hume.ai/blog/octave-2-launch), comprobado).
- **Sesame:** solo existe CSM-1B, un modelo base abierto (Apache 2.0) con 7 voces en DeepInfra a 7 USD por 1M caracteres ([OpenRouter](https://openrouter.ai/sesame/csm-1b), reportado). Sin Marcas documentadas ni aparición en AA: no entra.

## Motores locales (RTX 3090 de 24 GB)

### Fish Audio Drama 3

- Ranking: el primero de los de pesos abiertos en provider (1280, intervalo 1266-1294) y 1071 en controlled. AA, 2026-12-14. Comprobado. En controlled queda por debajo de S3 Pro (1176) por 105 puntos.
- Es un MoE de unos 35B totales y 3B activos; licencia "Fish Audio Community License" (la model card no aclara el uso comercial). 83 idiomas. Velocidad en H200: primer audio en 89 ms, RTF 0,13 en una sola petición. [Model card](https://huggingface.co/fishaudio/drama-3), 2026-12-14. Comprobado.
- VRAM: la model card oficial no da cifra. Una cuantización de la comunidad (EXL3 K6) mide 22,98 GiB en total y el autor dice que cabe en una tarjeta de 24-32 GB; RTF 0,48 en una NVIDIA GB10, no en una 3090 ([repo](https://huggingface.co/murphy01242/drama-3-exl3-4.14bpw), reportado). Opinión: cabe en la 3090 con 1 GiB de margen, justo y sin probar. Hay una vía de respaldo: la misma familia por API (`drama-3`, 15 USD por 1M bytes).
- Marcas: las de Fish (corchetes, `<whisper>…</whisper>`). Ejemplo de la model card: `[sighs] Fine. If we miss it, it's on you. [laughs] Well, maybe that's fair.` Multi-hablante `<|speaker:0|>` a `<|speaker:15|>`. Clona con un clip y su transcripción. Comprobado.

### Ming-3.0-tts (Ant Group)

- Ranking: 1175 en provider y 1072 en controlled, igual que Drama 3 en controlled. AA, 2026-12-14. Comprobado. No consta qué checkpoint (0.5b o tiny) mide AA.
- Dos modelos: `0.5b` denso y `tiny`, MoE de 7,9B con 1,3B activos. Licencia MIT. La doc no da VRAM; probó el 0.5b en H800 y H20 y recomienda H800 para tiny. [README](https://github.com/inclusionAI/Ming-3.0-tts), 2026-12-14. Comprobado. Opinión: el 0.5b cabe en 24 GB de sobra; el tiny (unos 16 GB en bf16) es plausible y está sin comprobar.
- Marcas (comprobado en el README):
  - 14 etiquetas paralingüísticas inline: `[Breathing]`, `[Cough]`, `[Sigh]`, `[Laughter]`, `[Surprise-ah]`, `[Surprise-oh]`, `[Dissatisfaction-hnn]`, `[Uhm]`, `[Confirmation-en]`, `[Question-ei]`, `[Question-ah]`, `[Question-en]`, `[Question-oh]`, `[Question-huh]`.
  - Emoción: parámetro `controls={"emotion": ...}` con 7 valores (happy, sad, angry, fear, disgust, surprise, neutral) más una referencia, o una instrucción libre en una frase: `Speak in a warm, intimate storytelling voice, with a gentle pace and a hint of nostalgia.`
  - Ejemplo: `[Sigh]雨还是没有停，[Cough]我们恐怕只能把活动改到室内了。`
- Clona (con la transcripción de la Referencia) y diseña (`controls={"style": ...}` sin audio). Diálogo multi-hablante: tarea `podcast` del modelo tiny, `speaker_N:` con una Referencia por hablante. Es el único local de la lista que clona, diseña y hace diálogo en un mismo modelo.

### Higgs TTS 3 (Boson AI)

- Ranking: "Higgs Audio V3 TTS" 1031 en provider y 962 en controlled (junio 2026). AA, 2026-12-14. Comprobado. La model card dice el mayor win-rate (53,65 %) en el benchmark Emergent TTS entre los modelos que lista, no un Elo de AA.
- 4B parámetros (la Hub lista 5B en BF16). Licencia de investigación y no comercial; hay un permiso de creador. Sin cifra de VRAM; la velocidad se midió en una H100 (RTF 0,15-0,26). [Model card](https://huggingface.co/bosonai/higgs-audio-v3-tts-4b), 2026-12-14. Comprobado. Opinión: 4B en bf16 son unos 10 GB, cabe.
- Marcas: la sintaxis más estructurada de los locales, `<|categoría:valor|>`, a mitad de frase. 21 emociones (`elation`, `anger`, `sadness`...), 3 estilos (`singing`, `shouting`, `whispering`), 9 efectos (`cough`, `laughter`, `crying`, `screaming`, `burping`, `humming`, `sigh`, `sniff`, `sneeze`), cada efecto seguido de su onomatopeya, y prosodia de velocidad, tono y expresividad. Ejemplo: `<|sfx:laughter|>Haha`. Clona con una Referencia y su transcripción; no diseña voces. Comprobado.
- La model card nombra el repo `higgs-tts-3-4b` y el README `higgs-audio-v3-tts-4b`: confirma el nombre al descargar.

### IndexTTS2 y 2.5 (bilibili)

- No está en ninguna arena de AA: sin Elo ciego público. Comprobado que falta; el hueco es un riesgo.
- Licencia bilibili Model Use License. Sin cifra de VRAM; RTF 0,21 (2.5, bf16) y 0,33 (2, fp16) en una RTX 4090. [README](https://github.com/index-tts/index-tts), 2026-12-14. Comprobado. Idiomas del 2.5: chino, inglés, japonés, español y árabe.
- Marcas: no hay etiquetas inline. La emoción entra por 4 vías, todas por código (comprobado en el README): un clip de referencia de emoción (`emo_audio_prompt`, `emo_alpha` 0-1), un vector de 8 valores (`emo_vector=[0,0,0.8,0,0,0,0,0]` en el orden happy, angry, sad, afraid, disgusted, melancholic, surprised, calm), una emoción deducida del texto (`use_emo_text=True`) y una descripción aparte (`emo_text`). No documenta sonidos no verbales: la risa y los suspiros tendrían que venir de un clip de emoción o escribirse como texto.
- Clona desde una Referencia; la voz y la emoción van separadas, lo que encaja con "la voz del mismo personaje en cada emoción". Es el candidato para medir esa nota.

### Otros locales (reserva o descartados)

- **Step Audio EditX:** 1098 en provider. 3B, Apache 2.0 (el código; los pesos no se aclaran), 12-15 GB estándar y 8-10 GB con AWQ 4 bits. Edita una línea ya generada: `--edit-type emotion --edit-info fear`, `style` con `whisper`, y `paralinguistic` con `[laugh]`, `[sigh]`, `[cough]`, `[giggle]` ([README](https://github.com/stepfun-ai/Step-Audio-EditX), comprobado). Entra como reserva: es un flujo de edición, no una marca en el guion.
- **Breeze TTS 2:** 1230 en provider pero 1016 en controlled, y pesos de uso no comercial ([reportado](https://wavespeed.ai/blog/commercial-compliance/breeze-tts-2-review/)). Lidera pesos abiertos solo con sus propias voces. Inglés y chino.
- **Voxtral TTS (Mistral):** 1095 / 1003. Pesos CC BY-NC 4.0, y el clonado de voz propia parece limitado a la API (reportado, discrepa entre fuentes). La doc de Mistral marca el modelo como obsoleto desde el 2026-10-31 (reportado).
- **Chatterbox:** 1021 / 934. El README declara el proyecto retirado desde 2026-08 y sin mantenimiento. Etiquetas `[laugh]`, `[chuckle]`, `[cough]` en Turbo ([README](https://github.com/resemble-ai/chatterbox), comprobado).
- **VibeVoice:** 955 en provider. Microsoft retiró el código de TTS del repo; solo queda el modelo Realtime 0.5B ([README](https://github.com/microsoft/VibeVoice), comprobado).
- **Kokoro 82M:** 1059 en provider, 82M parámetros, sin clonado ni Marcas: sirve de suelo de calidad, no entra.
- **Dia, Orpheus, CosyVoice, F5-TTS, OpenAudio/Fish Speech y los demás:** no aparecen en el top de las arenas (OpenAudio S1 Mini: 1043 / 1010) y no se investigaron a fondo. No comprobado.

## La pregunta de fondo: cuánto ganan los de pago a los locales

Datos de AA, 2026-12-14 (comprobado). La diferencia en puntos Elo es lo comprobado; las probabilidades de victoria usan la fórmula estándar de Elo (400 puntos por factor 10) y son mi cálculo.

| Comparación | Pago | Local | Diferencia | Prob. de victoria del pago |
|---|---|---|---|---|
| Provider, el mejor de cada grupo | 1355 (Qwen-Audio-3.1) | 1280 (Drama 3) | 75 | 61 % |
| Provider, mediana de los 3 mejores | 1346 | 1240 | 106 | 64 % |
| Controlled, el mejor de producción | 1214 (Qwen-Audio-3.1) | 1072 (Ming-3.0) | 142 | 69 % |
| Controlled, Eleven v4 frente al mejor local | 1157 | 1072 | 85 | 62 % |
| Controlled, el mismo modelo de Fish en API y local | 1176 (S3 Pro) | 1071 (Drama 3) | 105 | 64 % |

Lectura (opinión mía sobre los datos):

- En el ranking que se parece a esta prueba (la misma voz clonada), los de pago ganan a los locales por 85-140 puntos, y a los locales de menor tamaño por mucho más (Higgs V3 962, Chatterbox 934). Un oyente prefiere el pago en 6 de cada 10 comparaciones. Es una ventaja clara pero lejos de abrumadora.
- Con voces propias de cada motor (provider), la distancia baja a 75 puntos: Drama 3 (1280) supera a motores de pago como Eleven v3 (1197) y Sonic 3.5 (1197).
- Los mejores locales son recientes: Drama 3 y Ming-3.0 salieron en 2026-10. Los de 2025 (Chatterbox, Kokoro, VibeVoice, OpenAudio S1 Mini) están a 150-300 puntos del pago.
- Límites del dato: AA mide la naturalidad de oído, no la emoción pedida ni las Marcas, que son el eje de esta prueba. Un motor local cuantizado en la 3090 puede rendir peor que la versión que AA evalúa en su infraestructura. La prueba a ciegas del proyecto es la que decide.

## Lista corta recomendada para la prueba a ciegas (7 motores)

El orden no es una puntuación. Opinión mía, con la razón de cada uno:

1. **Eleven v4** (pago): la referencia del sector y el vocabulario más rico de Marcas en lenguaje natural (`[whispers]`, `[sighs]`, `[laughs harder]`), con diálogo. Starter: 6 USD/mes, primer mes 1 USD.
2. **Fish Audio S3 Pro** (pago): Elo de los 4 primeros en las dos arenas, Marcas libres más etiquetas pareadas, diálogo y diseño de voz. 15 USD por 1M bytes: la prueba entera cuesta céntimos.
3. **Qwen-Audio-3.1-TTS-Plus** (pago): primero en provider y segundo en controlled, con etiquetas de control y no verbales más un parámetro `instruction` para las dos formas de dirigir. Riesgo: acceso desde Europa por la región de Singapur. QwenAudio4-TTS-Preview (primero en controlled) se mira si la doc existe cuando se monte la prueba.
4. **Fish Audio Drama 3** (local): el mejor local en provider; con S3 Pro mide en la misma familia cuánto se pierde al correr en casa. Riesgo: 22,98 GiB cuantizado, sin probar en una 3090.
5. **Ming-3.0-tts** (local): MIT, clona, diseña, 14 etiquetas no verbales y diálogo. Riesgo: sin cifra de VRAM del modelo tiny.
6. **Higgs TTS 3** (local): las Marcas más estructuradas de un local (21 emociones, 9 efectos, prosodia). Su Elo ciego es bajo (962 en controlled), y sirve para medir cuánto pesa la sintaxis frente a la naturalidad.
7. **IndexTTS2.5** (local): la emoción se separa de la voz (clip, vector o texto). Sin Elo ciego ni etiquetas no verbales: sirve para medir la nota "voz del mismo personaje".

Reserva: Gemini 3.8 Flash TTS (precio bajo, estilo en lenguaje natural y 2 hablantes) y Step Audio EditX (edición posterior de la emoción).

Descartados con razón: Hume Octave (retirado), Simba 3.5 (no aplica las etiquetas de emoción), Chatterbox y VibeVoice (abandonados), Kokoro (sin clonado ni Marcas), Seed TTS 3.0 (acceso y doc sin comprobar), Breeze TTS 2 y Voxtral TTS (un Elo que cae con voces clonadas, y de pesos no comerciales, que solo informa).

## Presupuesto de la prueba (30 EUR)

- Los 3 motores de pago se pagan por uso o con un plan de un mes: Eleven Starter (6 USD, primer mes 1 USD), Fish Plus (11 USD) o su API, y Qwen por uso. Una prueba de unos 10 000 caracteres por motor queda muy por debajo de 30 EUR en total. Comprobado en las páginas de precios de arriba; la cifra total es una estimación mía.
- Los 4 locales no cuestan nada más que el tiempo de montarlos.

## Qué falta por comprobar

- La sintaxis exacta de las Marcas se prueba con una llamada real: las páginas se leyeron con un resumen.
- El Elo de AA se re-lee el día de la prueba: cambia cada semana.
- Qué checkpoint de Ming mide AA, la VRAM real de Ming tiny y de Drama 3 en una 3090, y el acceso a la región de Singapur de Alibaba.
- El precio de Gemini 3.8 Flash TTS, la API Text to Dialogue de ElevenLabs y la doc de QwenAudio4-TTS-Preview.
- Dia, Orpheus, CosyVoice y F5-TTS no se investigaron.
