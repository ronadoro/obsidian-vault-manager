# Proyecto: Enlazador de Vault Obsidian

## Que es

Herramienta Python para gestionar un vault de Obsidian usado como base de conocimiento
del curso **BigSchool — Master en Desarrollo con IA**.

El vault contiene notas de clase organizadas por modulos. Muchas notas llegaron sin
metadatos YAML (frontmatter). El enlazador las procesa automaticamente.

## Que hace el enlazador

1. **Inyecta frontmatter YAML** en cada nota `.md` que no tenga `---` al inicio.
   Los metadatos se infieren de la ruta: modulo, subcarpeta, nombre de archivo.

2. **Genera MOCs** (`_MOC_<modulo>.md`) por cada carpeta de modulo.
   Son indices navegables con wikilinks a todas las notas del modulo.

3. **Genera el indice global** (`00_INDICE_GLOBAL.md`) con la jerarquia completa del vault.

## Quien lo usa

Ronald Orozco Daza — estudiante del Master BigSchool.
Usa Obsidian como segundo cerebro para las notas del curso.

## Objetivo final

Que todas las notas del vault tengan:
- Frontmatter YAML con tags, modulo, subseccion, leccion, tipo, estado, fecha
- Wikilinks entre notas relacionadas
- MOC por modulo para navegacion rapida
- Indice global como punto de entrada

## Estado del proyecto (junio 2026)

- Modulos en config.yaml: 00 al 08 (9 modulos) — todos mapeados
- Total de notas en el vault: ~278 archivos .md — todas con frontmatter YAML inyectado
- MOCs generados por cada modulo
- 00_INDICE_GLOBAL.md generado
- Plugin Dataview instalado y funcionando en Obsidian
- **El proyecto esta completo y operativo**

## Tecnologia

- Python 3.13
- Librerias: `pathlib`, `re`, `datetime`, `yaml` (pyyaml)
- Entorno virtual: `.venv/`
- Sin base de datos — opera directamente sobre archivos .md
