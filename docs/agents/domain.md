# Los docs de dominio

Las engineering skills leen así los docs de dominio de esta repo cuando trabajan en esta repo.

## Antes de trabajar, lee esto

- **`GLOSSARY.md`** en la raíz.
- **`docs/adr/`**: lee los ADR que tocan la zona donde vas a trabajar.

Un archivo que no existe no se nombra: sigue sin avisar, y no propongas crearlo. La skill `/domain-modeling` (desde `/grill-with-docs` y `/improve-codebase-architecture`) crea cada uno cuando un término o una decisión queda resuelto.

## La estructura

Esta repo es single-context:

```
/
├── GLOSSARY.md
└── docs/adr/
    ├── 0001-<decisión>.md
    └── 0002-<decisión>.md
```

## El vocabulario del glosario

Un concepto del dominio en tu salida (el título de una issue, una pregunta de un grilling, una sección de un doc) usa el término de `GLOSSARY.md`. No uses un sinónimo que el glosario evita.

Un concepto que falta en el glosario es una señal. O inventas un lenguaje que el proyecto no usa, y lo reconsideras, o hay un hueco real, y lo anotas para `/domain-modeling`.

## Un conflicto con un ADR

Una salida que contradice un ADR lo dice de forma explícita, y no lo pisa en silencio:

> _Contradice el ADR-0007 (<título>), pero vale la pena reabrirlo porque…_
