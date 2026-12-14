# Las voces de los personajes

Las voces generadas por IA para los personajes de una producción, y la prueba que elige el motor que las genera.

## El lenguaje

**Motor** (_engine_):
Un modelo de TTS que convierte una línea en audio, de pago en la nube o local.
_Evita_: modelo, herramienta, proveedor

**Personaje** (_character_):
Una persona de la producción, con una voz fija y una personalidad que se oye en todas sus emociones.

**Referencia** (_reference_):
La grabación de unos segundos de la voz de un personaje, para un motor que clona la voz.

**Descripción de voz** (_voice description_):
El texto que describe la voz de un personaje, para un motor que diseña la voz, como "mujer de 40 años, ronca, sarcástica".

**Guion** (_script_):
Las líneas de la prueba, en 2 capas: la capa de texto, igual para todos los motores, y la capa de marcas, una por motor.

**Línea** (_line_):
Lo que dice un personaje de una vez, con su intención.
_Evita_: frase, réplica

**Intención** (_intent_):
La emoción y la forma de decir una línea, escrita en palabras de director, como "sorprendido, se le escapa la risa".

**Marca** (_tag_):
La traducción de una intención a la sintaxis de un motor, como `[shocked]` o `(laughs)`.
_Evita_: etiqueta, tag

**Batería** (_battery_):
Las líneas sueltas del guion, una por caso difícil, por categoría: emoción fuerte, risa, susurro, pregunta, cambio de emoción.

**Escena** (_scene_):
Un diálogo corto de 2 personajes del guion, que mide la personalidad y si las líneas suenan a conversación.

**Tier**:
Un grupo de idiomas que la prueba resuelve en orden: el tier 1 es el inglés, el tier 2 el español, y el tier 3 el chino, el japonés y el hindi.

**Prueba a ciegas** (_blind test_):
La comparación de los motores en la que el oyente oye la misma línea de cada motor sin saber cuál es, y pone 3 notas: la naturalidad, la emoción pedida y la voz del mismo personaje.
