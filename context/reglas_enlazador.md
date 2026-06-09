# Reglas de negocio del Enlazador

## Que NO modifica nunca

- Archivos que ya tienen `---` al inicio (tienen frontmatter) — se saltan sin tocar
- Archivos `_MOC_*.md` — son generados, no se procesan como notas normales
- Archivo `00_INDICE_GLOBAL.md` — es generado, se sobreescribe en cada ejecucion

## Como infiere los metadatos (sin leer el contenido)

Solo usa la **ruta del archivo** para inferir todos los metadatos:

| Dato         | Origen                                      |
|--------------|---------------------------------------------|
| `modulo`     | Nombre de la carpeta de primer nivel        |
| `subseccion` | Nombre de la subcarpeta (o el modulo si no hay sub) |
| `leccion`    | Nombre del archivo sin extension            |
| `tags`       | Combinacion de fijos + inferidos del nombre |
| `tipo`       | Siempre `clase`                             |
| `estado`     | Siempre `completo`                          |
| `fecha`      | Fecha de ejecucion del script               |

## Tags que se agregan segun el nombre del archivo

| Patron en nombre        | Tag agregado        |
|-------------------------|---------------------|
| `solid`                 | `solid`             |
| `clean` o `arquitectura`| `clean-architecture`|
| `llm` o `ia-generativa` o `generativa` | `llm` |
| `rag`                   | `rag`               |
| `test` o `testing`      | `testing`           |
| `docker`                | `docker`            |
| `prompting`             | `prompting`         |
| `agentes` o `agent`     | `ai-agents`         |

## Tags fijos en toda nota

Siempre se agregan: `bigschool`, `<tag-modulo>`, `<tag-tema>`
donde tag-modulo y tag-tema vienen del mapa `modulos` en `config.yaml`.

## Limpieza de wikilinks de cabecera (patron antiguo)

Si la nota comienza con lineas del tipo `[[BigSchool]],[[Seccion]],...`
(wikilinks en la primera linea, sin frontmatter), esas lineas se eliminan
antes de inyectar el frontmatter. Esa informacion pasa al YAML.

## Flujo de ejecucion (orden de pasos)

1. Escanea recursivamente todos los `.md` del vault
2. Por cada nota (excepto MOCs e INDICE): inyecta frontmatter si falta
3. Por cada carpeta de modulo: genera `_MOC_<modulo>.md` con wikilinks agrupados por subcarpeta
4. Genera `00_INDICE_GLOBAL.md` con jerarquia completa del vault

## Limitaciones conocidas

- Los modulos 07 y 08 no estan en `config.yaml` — reciben tag `sin-modulo`
- No detecta notas duplicadas ni conflictos de nombre entre subcarpetas
- La `fecha` del frontmatter es la fecha de ejecucion, no la fecha original de la nota
- No actualiza frontmatter existente aunque los metadatos sean incorrectos

## Pendiente / deuda tecnica

- Agregar modulos 07 y 08 a `config.yaml`
- Agregar logica para actualizar frontmatter desactualizado (modo --actualizar)
- Considerar validar que el vault_path existe antes de escanear
