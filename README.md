# Jurisprudencia penal de la Corte Constitucional del Ecuador

Buscador curado de sentencias y autos de la Corte Constitucional del Ecuador en materia penal. Cada ficha resume la regla que fija la decisión, las normas que toca (COIP, Constitución, LOGJCC) y enlaza al documento oficial en el sistema de la Corte.

**Ver el buscador:** https://borispavel.github.io/jurisprudencia-penal-cc-ecuador/

## Cómo está hecho

- `data/sentencias.json`: la base de datos. Una entrada por decisión.
- `index.html`: el buscador (HTML y JavaScript, sin dependencias). Busca por texto y filtra por tema.
- `scripts/validar.py`: revisa que cada entrada tenga los campos obligatorios y un enlace oficial.

## Criterio editorial

1. Solo entran decisiones leídas en su texto oficial; el resumen es propio y cita los párrafos que sostienen la regla.
2. El enlace va al documento publicado por la Corte Constitucional (esacc.corteconstitucional.gob.ec).
3. Cada ficha indica la fecha de verificación. Si una decisión es modificada o superada, se marca.
4. Las fichas son información, no asesoría legal: lo que vale es el texto oficial.

## Formato de una entrada

```json
{
  "id": "2890-19-EP/23",
  "tipo": "Sentencia",
  "accion": "Acción extraordinaria de protección",
  "fecha": "2023-06-28",
  "temas": ["Casación penal", "Derecho a recurrir"],
  "normas": ["COIP art. 657"],
  "regla": "Resumen de la regla que fija, con los párrafos citados.",
  "enlace": "https://esacc.corteconstitucional.gob.ec/...",
  "verificado": "2026-12-13"
}
```

## Autor

Abg. Boris Pavel Aguirre Carrión, Consorcio Jurídico Aguirre Carrión (Loja, Ecuador).
[boris.aguirrecarrion.com](https://boris.aguirrecarrion.com/) · [Artículos de derecho penal](https://aguirrecarrion.com/articulos/)

## Licencia

Código: MIT. Fichas y resúmenes: CC BY 4.0 (cita la fuente). Las decisiones de la Corte Constitucional son documentos públicos.
