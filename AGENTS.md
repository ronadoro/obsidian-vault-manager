# AGENT.md — Enlazador de Vault Obsidian

## Contexto obligatorio — leer al inicio de cada sesion

Todo agente debe leer estos archivos antes de trabajar en el proyecto:

- `CLAUDE.md` — instrucciones del proyecto (comandos, restricciones, archivos clave)
- `context/proyecto.md` — descripcion completa del proyecto y sus objetivos
- `context/vault_estructura.md` — snapshot del vault: modulos, subcarpetas, conteo de notas
- `context/reglas_enlazador.md` — logica de negocio del enlazador

## Proposito

Script Python que automatiza la gestion de metadatos en un vault de Obsidian estructurado por modulos del curso BigSchool (Master en Desarrollo con IA).

## Capacidades

1. Inyectar frontmatter YAML en notas que no lo tienen (infiere todos los campos desde la ruta del archivo)
2. Generar un MOC (`_MOC_<modulo>.md`) por cada carpeta de modulo con wikilinks agrupados por subcarpeta
3. Generar un indice global jerarquico (`00_INDICE_GLOBAL.md`) con todas las notas del vault
4. Generar un snapshot del estado del vault en `context/vault_estructura.md`

## Archivos clave

| Archivo | Rol |
|---|---|
| `enlazador.py` | Logica principal: frontmatter, MOCs, indice global |
| `generar_contexto.py` | Regenera `context/vault_estructura.md` desde el vault real |
| `config.yaml` | Configuracion local (ruta del vault + mapa de modulos). NO en repo |
| `config.example.yaml` | Plantilla publica de config.yaml |
| `context/reglas_enlazador.md` | Logica de negocio completa del script |
| `context/vault_estructura.md` | Snapshot del vault: modulos, subcarpetas, conteo de notas |

## Configuracion

Copiar `config.example.yaml` a `config.yaml` y editar:

```yaml
vault_path: "C:/ruta/absoluta/al/vault/BigSchool"

modulos:
  "00. Introduccion":
    - "modulo-00"
    - "introduccion"
  # ... un entry por cada carpeta de modulo del vault
```

`config.yaml` esta en `.gitignore`. Nunca commitear — contiene rutas absolutas locales.

## Comandos

```powershell
# Procesar el vault: inyectar frontmatter + generar MOCs + generar indice global
python enlazador.py

# Regenerar snapshot de contexto (ejecutar despues de agregar notas nuevas al vault)
python generar_contexto.py
```

## Reglas de negocio criticas

- El script NO modifica archivos que ya tienen frontmatter (bloque `---` al inicio). Son intocables.
- El script NO procesa ni modifica `_MOC_*.md` ni `00_INDICE_GLOBAL.md` — son archivos generados.
- Todos los metadatos se infieren exclusivamente desde la ruta del archivo. El contenido de la nota no se lee.
- Los MOC y el indice global se sobreescriben en cada ejecucion. No editarlos manualmente.
- El vault esta en OneDrive: `C:/Users/ronal/OneDrive/Documentos/Obsidian Vault/BigSchool`

## Tags inferidos automaticamente

El script detecta palabras clave en el nombre del archivo y agrega tags adicionales:

| Palabra clave en nombre de archivo | Tag agregado |
|---|---|
| `solid` | `solid` |
| `clean`, `arquitectura` | `clean-architecture` |
| `llm`, `ia-generativa`, `generativa` | `llm` |
| `rag` | `rag` |
| `test`, `testing` | `testing` |
| `docker` | `docker` |
| `prompting` | `prompting` |
| `agentes`, `agent` | `ai-agents` |

Tags fijos en toda nota: `bigschool`, `<tag-modulo>`, `<tag-tema>` (definidos en config.yaml).

## Frontmatter generado

```yaml
---
tags:
  - bigschool
  - modulo-03
  - ingenieria-software
  - solid
modulo: "03. ingenieria de software"
subseccion: "buenas practicas"
leccion: "principios solid"
tipo: clase
estado: completo
fecha: "2026-06-10"
---
```

Todos los campos son inferidos desde la ruta. `tipo` es siempre `clase`. `estado` es siempre `completo`. `fecha` es la fecha de ejecucion del script.

## Estado del proyecto

- **Notas procesadas:** ~278 archivos `.md`
- **Modulos mapeados en config.yaml:** 9 (00 al 08)
- **Plugin Obsidian activo:** Dataview (usa los tags del frontmatter para consultas)
- **Advertencia:** Los modulos `07. Flujo de Desarrollo con IA` y `08. Calidad` existen en el vault pero pueden no estar en `config.yaml`. Las notas de esos modulos reciben tag `sin-modulo` si la carpeta no esta mapeada. Verificar `config.yaml` si se agregan modulos nuevos.
